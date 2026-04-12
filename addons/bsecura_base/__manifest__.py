{
    "name": "Bsecura Base",
    "version": "19.0.1.0.0",
    "summary": "Core data models and shared foundations for Bsecura",
    "category": "Hidden",
    "author": "Bsecura",
    "license": "LGPL-3",
    "depends": ["base", "mail", "bsecura_security"],
    "data": [
        "security/ir.model.access.csv",
        "views/bsecura_site_views.xml",
        "views/res_company_views.xml",
        "views/menu.xml"
    ],
    "installable": True,
    "application": False,
}
