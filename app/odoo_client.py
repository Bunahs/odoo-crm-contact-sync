
import xmlrpc.client

from app.config import config


class OdooClient:
    def __init__(self):
        self.url = config.ODOO_URL.rstrip("/")
        self.db = config.ODOO_DB
        self.username = config.ODOO_USERNAME
        self.password = config.ODOO_PASSWORD

        self.common = xmlrpc.client.ServerProxy(
            f"{self.url}/xmlrpc/2/common"
        )

        self.uid = self.common.authenticate(
            self.db,
            self.username,
            self.password,
            {}
        )

        if not self.uid:
            raise Exception(
                "Không thể đăng nhập Odoo. "
                "Hãy kiểm tra URL, database, username và password."
            )

        self.models = xmlrpc.client.ServerProxy(
            f"{self.url}/xmlrpc/2/object"
        )

    def get_model_fields(self, model_name):
        return self.models.execute_kw(
            self.db,
            self.uid,
            self.password,
            model_name,
            "fields_get",
            [],
            {"attributes": ["string", "type"]}
        )

    def find_lead_by_email(self, email):
        lead_ids = self.models.execute_kw(
            self.db,
            self.uid,
            self.password,
            "crm.lead",
            "search",
            [[("email_from", "=", email)]],
            {"limit": 1}
        )

        return lead_ids[0] if lead_ids else None

    def create_lead(self, lead_data):
        return self.models.execute_kw(
            self.db,
            self.uid,
            self.password,
            "crm.lead",
            "create",
            [lead_data]
        )
