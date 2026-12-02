{
    "name": "CRM Contact Sync",
    "version": "19.0.1.0.0",
    "category": "Sales/CRM",
    "summary": "Synchronize CRM contacts from Odoo1 to Odoo2",
    "author": "Saigon Trade",
    "license": "LGPL-3",
    "depends": [
        "crm",
        "crm_event_fields",
        "crm_contact_fields"
    ],
    "data": [
        "views/crm_lead_views.xml"
    ],
    "installable": True,
    "application": False,
}
