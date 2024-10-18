# -*- coding: utf-8 -*-
##############################################################################
#
#    ArtLineStudio Ltd.
#    Copyright (C) 2020-TODAY ArtLineStudio(<https://artline-erp.ru/>).
#    Author: George Yanguzov(<george@artlinespb.ru>)
#    License OPL-1
#
##############################################################################
{
    "name": "Autocomplete Russian company details",
    "summary": """
        Autofill company details by INN from dadata.ru""",
    # 'description': """ """,
    "author": "ArtLine",
    "company": "ArtLineStudio LTD",
    "website": "https://artline-erp.ru/",
    "category": "Uncategorized",
    "version": "17.0.1.0",
    "depends": [
        "base",
        "account",
        "sale_management",
    ],
    "data": [
        "views/res_config_view.xml",
        "views/res_partner_view.xml",
    ],
    "license": "OPL-1",
    "support": "george@artlinespb.ru",
    "price": 100.00,
    "currency": "EUR",
}
