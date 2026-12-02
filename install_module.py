from app.odoo_client import OdooClient

client = OdooClient()

module_ids = client.models.execute_kw(
    client.db,
    client.uid,
    client.password,
    "ir.module.module",
    "search",
    [[("name", "=", "crm_event_fields")]]
)

if not module_ids:
    print("KHONG TIM THAY MODULE")
else:
    result = client.models.execute_kw(
        client.db,
        client.uid,
        client.password,
        "ir.module.module",
        "button_immediate_install",
        [module_ids]
    )
    print("KET QUA CAI DAT:", result)
