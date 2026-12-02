import xmlrpc.client
from app.config import config

ODOO_SYSTEMS = [
    {
        "name": "Odoo1",
        "url": "http://localhost:8070",
        "db": "sgt_odoo_01",
    },
    {
        "name": "Odoo2",
        "url": "http://localhost:8071",
        "db": "sgt_odoo_02",
    },
]

username = config.ODOO_USERNAME
password = config.ODOO_PASSWORD

for system in ODOO_SYSTEMS:
    print(f"\n===== {system['name']} =====")

    common = xmlrpc.client.ServerProxy(
        f"{system['url']}/xmlrpc/2/common"
    )

    uid = common.authenticate(
        system["db"],
        username,
        password,
        {}
    )

    if not uid:
        print("Authentication failed")
        continue

    models = xmlrpc.client.ServerProxy(
        f"{system['url']}/xmlrpc/2/object"
    )

    fields_info = models.execute_kw(
        system["db"],
        uid,
        password,
        "res.partner",
        "fields_get",
        [["mobile", "event", "event_location"]],
        {"attributes": ["type", "string"]}
    )

    for field in ["mobile", "event", "event_location"]:
        if field in fields_info:
            print(f"[OK] {field}: {fields_info[field]}")
        else:
            print(f"[MISSING] {field}")