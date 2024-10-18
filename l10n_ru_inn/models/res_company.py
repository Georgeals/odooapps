from odoo import fields, models


class ResCompany(models.Model):
    _inherit = "res.company"

    api_key_dadata_ru = fields.Char(
        string="api key dadata.ru", help="api key dadata.ru"
    )
