
import os
import xmlrpc.client
import logging

_logger = logging.getLogger(__name__)


class Odoo2Client:
    def __init__(self):
        self.url = os.getenv("ODOO2_URL", "").rstrip("/")
        self.db = os.getenv("ODOO2_DB", "")
        self.username = os.getenv("ODOO2_USERNAME", "")
        self.password = os.getenv("ODOO2_PASSWORD", "")

        self.uid = None
        self.models = None

    def connect(self):
        """Connect and authenticate with Odoo2."""
        if not all([self.url, self.db, self.username, self.password]):
            raise ValueError(
                "Odoo2 connection configuration is incomplete."
            )

        common = xmlrpc.client.ServerProxy(
            f"{self.url}/xmlrpc/2/common",
            allow_none=True
        )

        self.uid = common.authenticate(
            self.db,
            self.username,
            self.password,
            {}
        )

        if not self.uid:
            raise ConnectionError("Odoo2 authentication failed.")

        self.models = xmlrpc.client.ServerProxy(
            f"{self.url}/xmlrpc/2/object",
            allow_none=True
        )

        _logger.info("Successfully connected to Odoo2.")
        return True

    def execute(self, model, method, args=None, kwargs=None):
        """Execute a method on an Odoo2 model."""
        if not self.uid or not self.models:
            self.connect()

        return self.models.execute_kw(
            self.db,
            self.uid,
            self.password,
            model,
            method,
            args or [],
            kwargs or {}
        )

    def upsert_contact(self, values, partner_id=None):
        """Create or update a Contact on Odoo2."""

        email = values.get("email")
        phone = values.get("phone")

        if not email and not phone and not partner_id:
            raise ValueError(
                "Cannot synchronize Contact without email or phone."
            )

        contact_id = False

        # 1. Prioritize the previously synchronized Contact ID.
        if partner_id:
            existing = self.execute(
                "res.partner",
                "search",
                [[("id", "=", partner_id)]],
                {"limit": 1}
            )

            if existing:
                contact_id = existing[0]

        # 2. Search by email.
        if not contact_id and email:
            existing = self.execute(
                "res.partner",
                "search",
                [[("email", "=", email)]],
                {"limit": 1}
            )

            if existing:
                contact_id = existing[0]

        # 3. Search by phone.
        if not contact_id and phone:
            existing = self.execute(
                "res.partner",
                "search",
                [[("phone", "=", phone)]],
                {"limit": 1}
            )

            if existing:
                contact_id = existing[0]

        # 4. Update existing Contact or create a new one.
        if contact_id:
            self.execute(
                "res.partner",
                "write",
                [[contact_id], values]
            )

            _logger.info(
                "Updated Odoo2 Contact ID: %s",
                contact_id
            )
        else:
            contact_id = self.execute(
                "res.partner",
                "create",
                [values]
            )

            _logger.info(
                "Created Odoo2 Contact ID: %s",
                contact_id
            )

        return contact_id
