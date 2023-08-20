# -*- coding: utf-8 -*-
##############################################################################
#
#    ArtLineStudio Ltd.
#    Copyright (C) 2020-TODAY ArtLineStudio(<https://artlinespb.ru/>).
#    Author: George Yanguzov(<george@artlinespb.ru>)
#    License OPL-1
#
##############################################################################

import requests
import json

from odoo import fields, models, api
from datetime import date
from odoo.exceptions import UserError

# import logging
# Get the logger
# _logger = logging.getLogger(__name__)

class Partner(models.Model):
    _inherit = 'res.partner'

    # Add a new column to the res.partner model, by default partners are not
    # instructors
    @api.multi
    def button_input_inn(self):

        akdd = self.env.user.company_id.api_key_dadata_ru
        if not akdd:
            raise UserError(('Please input api key dadata.ru on the page: Accounting > Configuration > Settings'))
        headers = {
            'Content-Type': 'application/json',
            'Accept': 'application/json',
            'Authorization': 'Token %s' % akdd,
        }
        inn = self.inn
        if not (inn):
            raise UserError(('Please input INN'))
        data = '{ "query": "%s" }' % inn
        response = requests.post('https://suggestions.dadata.ru/suggestions/api/4_1/rs/findById/party', headers=headers,
                                 data=data)
        if response.status_code != 200:
            tl = []
            for k, v in json.loads(response.text).items():
                tl.append(k + u': ' + v)
            text = u'\n'.join(tl)

            raise UserError(u'HTTP status code:' + str(response.status_code) + u'\n' + text)
        try:
            self.name = json.loads(response.text)['suggestions'][0]['value']
        except:
            raise UserError(('Organization not found.\nPlease check TIN'))
        try:
            self.kpp = json.loads(response.text)['suggestions'][0]['data']['kpp']
        except:
            pass
        self.okpo = json.loads(response.text)['suggestions'][0]['data']['okpo']
        # address
        addr_d = json.loads(response.text)['suggestions'][0]['data']['address']['data']
        country_iso_code = addr_d['country_iso_code']
        self.country_id = self.env['res.country'].search([('code', '=', country_iso_code)])
        self.zip = addr_d['postal_code']
        region_iso_code = addr_d['region_iso_code'].split('-')[-1]
        self.state_id = self.env['res.country.state'].search(
            [('code', '=', region_iso_code), ('country_id.code', '=', country_iso_code)], limit=1)
        city = []
        if addr_d['area_with_type']:
            city.append(addr_d['area_with_type'])
        if addr_d['city_with_type']:
            city.append(addr_d['city_with_type'])
        if addr_d['settlement_with_type']:
            city.append(addr_d['settlement_with_type'])
        self.city = u', '.join(city)
        street = []
        if addr_d['street_with_type']:
            street.append(addr_d['street_with_type'])
        if addr_d['house_type'] and addr_d['house']:
            street.append(addr_d['house_type'] + u' ' + addr_d['house'])
        if addr_d['block_type_full'] and addr_d['block']:
            street.append(addr_d['block_type_full'] + u' ' + addr_d['block'])
        if addr_d['flat_type'] and addr_d['flat']:
            street.append(addr_d['flat_type'] + u' ' + addr_d['flat'])
        self.street = u', '.join(street)
        egrul = json.loads(response.text)['suggestions'][0]['data']['address']['data']['source']
        state = json.loads(response.text)['suggestions'][0]['data']['state']
        dd = '-' * 15 + date.fromtimestamp(state['actuality_date'] / 1000).isoformat() + '-' * 15
        note = dd
        note = note + '\n' + date.fromtimestamp(
            state['actuality_date'] / 1000).isoformat() + ' — дата актуальности сведений'
        note = note + '\n' + date.fromtimestamp(state['registration_date'] / 1000).isoformat() + ' — дата регистрации'
        if state['status'] == 'ACTIVE':
            status = 'Действующая'
        elif state['status'] == 'LIQUIDATED':
            status = 'Ликвидированная'
        else:
            status = state['status']
        if state['liquidation_date']:
            liquidation_date = date.fromtimestamp(state['liquidation_date'] / 1000).isoformat()
        else:
            liquidation_date = ''
        note = note + '\n' + (str(status) + ' — статус организации')
        if state['status'] == 'LIQUIDATED':
            note = note + '\n' + (str(liquidation_date) + ' — дата ликвидации')
        note = (note + '\n' + 'адрес из ЕГРЮЛ - ').decode('utf') + egrul
        if self.comment is False:
            self.comment = note
        elif self.comment.find(dd) < 0:
            self.comment = self.comment + '\n' + note
        pid = self.id
        try:
            name = json.loads(response.text)['suggestions'][0]['data']['management']['name']
            function = json.loads(response.text)['suggestions'][0]['data']['management']['post']
            dis = json.loads(response.text)['suggestions'][0]['data']['management']['disqualified']

            if dis is None:
                comment = dd + '\nДисквалификация - отсутсвует\n' + dd
            elif type(dis) is long:
                comment = dd + '\n' + 'Дисквалификация - ' + date.fromtimestamp(
                    json.loads(response.text)['suggestions'][0]['data']['management'][
                        'disqualified'] / 1000).isoformat() + '\n' + dd
            else:
                comment = dd + '\n' + 'Дисквалификация - ' + str(
                    json.loads(response.text)['suggestions'][0]['data']['management']['disqualified']) + '\n' + dd

            if self.env['res.partner'].search([('name', '=', name)], limit=1).name:
                self.env['res.partner'].search([('name', '=', name)], limit=1).name = name
                self.env['res.partner'].search([('name', '=', name)], limit=1).function = function
                self.env['res.partner'].search([('name', '=', name)], limit=1).comment = comment.decode('utf')
                self.env['res.partner'].search([('name', '=', name)], limit=1).parent_id = pid
            else:
                # _logger.debug(name)
                maneger = self.create(
                    {'name': name, 'parent_id': pid, 'function': function, 'comment': comment.decode('utf')})
        except:
            pass
        return True


class ResCompany(models.Model):
    _inherit = "res.company"
    api_key_dadata_ru = fields.Char(string='api key dadata.ru', help='api key dadata.ru')


class AccountConfigSettings(models.TransientModel):
    _name = 'account.config.settings'
    _inherit = 'account.config.settings'

    api_key_dadataru = fields.Char(related='company_id.api_key_dadata_ru', string='api key dadata.ru',
                                   help='api key dadata.ru')
