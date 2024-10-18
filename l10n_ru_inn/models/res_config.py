from odoo import fields, models


class AccountConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    api_key_dadataru = fields.Char(
        related="company_id.api_key_dadata_ru",
        string="api key dadata.ru",
        help="api key dadata.ru",
        readonly=False,
    )
