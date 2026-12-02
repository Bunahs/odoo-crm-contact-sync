from app.odoo_client import OdooClient

client = OdooClient()

email = "nguyenvanan@example.com"

lead_id = client.find_lead_by_email(email)

if lead_id:
    print("LEAD DA TON TAI")
    print("Lead ID:", lead_id)
else:
    print("CHUA CO LEAD VOI EMAIL NAY")