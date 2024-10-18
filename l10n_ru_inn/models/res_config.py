from odoo import fields, models


class AccountConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    dadata_api_key = fields.Char(
        related="company_id.dadata_api_key",
        string="api key dadata.ru",
        help="api key dadata.ru",
        readonly=False,
    )
