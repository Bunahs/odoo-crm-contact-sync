
import logging

from odoo import api, fields, models

from ..services.odoo2_client import Odoo2Client

_logger = logging.getLogger(__name__)


class CrmLead(models.Model):
    _inherit = "crm.lead"

    local_contact_id = fields.Many2one(
        "res.partner",
        string="Local Contact",
        copy=False,
        readonly=True,
    )

    sync_status = fields.Selection(
        [
            ("pending", "Pending"),
            ("success", "Success"),
            ("failed", "Failed"),
        ],
        string="Odoo2 Sync Status",
        default="pending",
        copy=False,
        tracking=True,
    )

    sync_error = fields.Text(
        string="Odoo2 Sync Error",
        copy=False,
    )

    odoo2_partner_id = fields.Integer(
        string="Odoo2 Contact ID",
        copy=False,
        readonly=True,
    )

    sync_date = fields.Datetime(
        string="Last Sync Date",
        copy=False,
        readonly=True,
    )

    def _get_contact_values(self):
        self.ensure_one()

        contact_name = self.contact_name or self.name

        return {
            "name": contact_name,
            "email": self.email_from or False,
            "phone": self.phone or False,
            "mobile": self.mobile or False,
            "event": self.event or False,
            "event_location": self.event_location or False,
        }

    def _upsert_local_contact(self, values):
        self.ensure_one()

        Partner = self.env["res.partner"]

        contact = self.local_contact_id

        if not contact and values.get("email"):
            contact = Partner.search(
                [("email", "=", values["email"])],
                limit=1,
            )

        if not contact and values.get("phone"):
            contact = Partner.search(
                [("phone", "=", values["phone"])],
                limit=1,
            )

        if contact:
            contact.write(values)
        else:
            contact = Partner.create(values)

        self.with_context(skip_contact_sync=True).write({
            "local_contact_id": contact.id,
        })

        return contact

    def action_sync_contact_to_odoo2(self):
        for lead in self:
            try:
                values = lead._get_contact_values()

                if not values.get("email") and not values.get("phone"):
                    raise ValueError(
                        "Lead must have an email or phone number."
                    )

                # Create or update the local Contact on Odoo1.
                local_contact = lead._upsert_local_contact(values)

                # Synchronize the Contact to Odoo2.
                client = Odoo2Client()

                odoo2_partner_id = client.upsert_contact(
                    values,
                    partner_id=lead.odoo2_partner_id or None,
                )

                # Record successful synchronization.
                lead.with_context(skip_contact_sync=True).write({
                    "sync_status": "success",
                    "sync_error": False,
                    "odoo2_partner_id": odoo2_partner_id,
                    "sync_date": fields.Datetime.now(),
                })

                _logger.info(
                    "Lead %s synchronized successfully. "
                    "Odoo1 Contact: %s, Odoo2 Contact: %s",
                    lead.id,
                    local_contact.id,
                    odoo2_partner_id,
                )

            except Exception as error:
                _logger.exception(
                    "Failed to synchronize Lead %s to Odoo2",
                    lead.id,
                )

                lead.with_context(skip_contact_sync=True).write({
                    "sync_status": "failed",
                    "sync_error": str(error),
                    "sync_date": fields.Datetime.now(),
                })

        return True

    @api.model_create_multi
    def create(self, vals_list):
        leads = super().create(vals_list)

        if not self.env.context.get("skip_contact_sync"):
            leads.action_sync_contact_to_odoo2()

        return leads

    def write(self, vals):
        result = super().write(vals)

        sync_fields = {
            "contact_name",
            "email_from",
            "phone",
            "mobile",
            "event",
            "event_location",
        }

        if (
            not self.env.context.get("skip_contact_sync")
            and sync_fields.intersection(vals)
        ):
            self.action_sync_contact_to_odoo2()

        return result
