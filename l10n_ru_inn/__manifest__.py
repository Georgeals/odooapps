# -*- coding: utf-8 -*-
##############################################################################
#
#    ArtLineStudio Ltd.
#    Copyright (C) 2020-TODAY ArtLineStudio(<https://artlinespb.ru/>).
#    Author: George Yanguzov(<george@artlinespb.ru>)
#    License OPL-1
#
##############################################################################
{
    'name': "l10n_ru_inn",
    'summary': """
        Input company details by INN from dadata.ru""",

    'description': """
        Input company details by INN from dadata.ru
        
        Usage:
        
        To use input api key dadata.ru on the page: Accounting > Configuration > Settings
    """,
    'author': "ArtLine",
    'company': 'ArtLineStudio LTD',
    'website': "https://artlinespb.ru/",
    'category': 'Uncategorized',
    'version': '0.1',
    'depends': ['base', 'l10n_ru_doc'],
    'data': [
        'views/views.xml',
    ],
    'license': 'OPL-1',
    'support': 'george@artlinespb.ru',
    'price': 100.00,
    'currency': 'EUR',
}