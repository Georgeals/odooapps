from odoo import fields, models


class ResCompany(models.Model):
    _inherit = "res.company"

    dadata_api_key = fields.Char(string="api key dadata.ru", help="api key dadata.ru")
