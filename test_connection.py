from app.odoo_client import OdooClient

try:
    client = OdooClient()

    print("KET NOI ODOO THANH CONG")
    print("User ID:", client.uid)

    fields = client.get_model_fields("crm.lead")

    print("\nCAC TRUONG DU LIEU CRM.LEAD:")
    for field_name, field_info in fields.items():
        print(f"{field_name}: {field_info['type']}")

except Exception as error:
    print("KET NOI THAT BAI")
    print("Loi:", error)
