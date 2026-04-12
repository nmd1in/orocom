from odoo import fields, models


class ResCompany(models.Model):
    _inherit = "res.company"

    bs_company_code = fields.Char(
        string="Bsecura Company Code",
        help="Internal Bsecura company code used in integrations and reporting.",
    )
