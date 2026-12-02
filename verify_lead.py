from app.odoo_client import OdooClient

client = OdooClient()

leads = client.models.execute_kw(
    client.db,
    client.uid,
    client.password,
    "crm.lead",
    "read",
    [[1]],
    {
        "fields": [
            "name",
            "contact_name",
            "phone",
            "email_from",
            "event",
            "event_location"
        ]
    }
)

print("DU LIEU LEAD TRONG ODOO:")
print(leads)
