from odoo import api, fields, models


class BsecuraSite(models.Model):
    _name = "bsecura.site"
    _description = "Bsecura Customer Site"
    _inherit = ["mail.thread", "mail.activity.mixin"]
    _order = "name"

    name = fields.Char(required=True, tracking=True)
    code = fields.Char(required=True, tracking=True)
    active = fields.Boolean(default=True)
    company_id = fields.Many2one(
        "res.company",
        required=True,
        default=lambda self: self.env.company,
        index=True,
    )
    partner_id = fields.Many2one(
        "res.partner",
        string="Customer",
        required=True,
        domain="[(\"is_company\", \"=\", True)]",
        tracking=True,
        index=True,
    )
    manager_id = fields.Many2one("res.users", string="Site Manager")
    notes = fields.Text()

    _sql_constraints = [
        (
            "bsecura_site_code_company_uniq",
            "unique(code, company_id)",
            "Site code must be unique per company.",
        )
    ]

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get("code"):
                vals["code"] = vals["code"].strip().upper()
        return super().create(vals_list)

    def write(self, vals):
        if vals.get("code"):
            vals["code"] = vals["code"].strip().upper()
        return super().write(vals)
