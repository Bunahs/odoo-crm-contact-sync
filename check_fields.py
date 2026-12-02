
import xmlrpc.client
import getpass

ODOOS = [
    {
        "name": "Odoo1",
        "url": "http://localhost:8070",
        "db": "sgt_odoo_01",
        "username": "ethan@saigontrade.vn",
    },
    {
        "name": "Odoo2",
        "url": "http://localhost:8071",
        "db": "sgt_odoo_02",
        "username": "ethan@saigontrade.vn",
    },
]

password = getpass.getpass("Nhap mat khau Odoo: ")

CHECK_FIELDS = [
    "name",
    "contact_name",
    "email_from",
    "email",
    "phone",
    "mobile",
    "event",
    "event_location",
]

for odoo in ODOOS:
    print(f"\n===== {odoo['name']} =====")

    common = xmlrpc.client.ServerProxy(
        f"{odoo['url']}/xmlrpc/2/common"
    )

    uid = common.authenticate(
        odoo["db"],
        odoo["username"],
        password,
        {}
    )

    if not uid:
        print("Authentication failed!")
        continue

    models = xmlrpc.client.ServerProxy(
        f"{odoo['url']}/xmlrpc/2/object"
    )

    for model_name in ["crm.lead", "res.partner"]:
        fields = models.execute_kw(
            odoo["db"],
            uid,
            password,
            model_name,
            "fields_get",
            [],
            {"attributes": ["string", "type"]}
        )

        print(f"\nModel: {model_name}")

        for field in CHECK_FIELDS:
            if field in fields:
                print(
                    f"  {field}: "
                    f"{fields[field]['type']}"
                )
            else:
                print(f"  {field}: NOT FOUND")
