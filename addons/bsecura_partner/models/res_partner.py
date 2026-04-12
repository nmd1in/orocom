from odoo import fields, models


class ResPartner(models.Model):
    _inherit = "res.partner"

    bs_partner_type = fields.Selection(
        selection=[
            ("customer", "Customer"),
            ("vendor", "Vendor"),
            ("site", "Site"),
            ("employee", "Employee"),
        ],
        string="Bsecura Partner Type",
        help="Operational classification used across Bsecura modules.",
    )
    bs_site_id = fields.Many2one(
        "bsecura.site",
        string="Primary Site",
        help="Primary operating site linked to this contact/partner.",
    )
