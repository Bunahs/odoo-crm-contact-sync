from app.odoo_client import OdooClient

client = OdooClient()

modules = client.models.execute_kw(
    client.db,
    client.uid,
    client.password,
    "ir.module.module",
    "search_read",
    [[("name", "=", "crm_event_fields")]],
    {"fields": ["name", "shortdesc", "state"]}
)

print("TRANG THAI MODULE:")
print(modules)

fields = client.get_model_fields("crm.lead")

print("\nKIEM TRA TRUONG MOI:")
for field_name in ["event", "event_location"]:
    if field_name in fields:
        print(f"{field_name}: {fields[field_name]['type']}")
    else:
        print(f"{field_name}: CHUA TON TAI")