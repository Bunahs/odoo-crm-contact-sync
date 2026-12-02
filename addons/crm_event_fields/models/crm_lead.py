from odoo import models, fields


class CrmLead(models.Model):
    _inherit = "crm.lead"

    mobile = fields.Char(string="Mobile")
    event = fields.Char(string="Event")
    event_location = fields.Char(string="Event Location")
