# -*- coding: utf-8 -*-
##############################################################################
#
#    ArtLineStudio Ltd.
#    Copyright (C) 2020-TODAY ArtLineStudio(<https://artline-erp.ru/>).
#    Author: George Yanguzov(<george@artlinespb.ru>)
#    License OPL-1
#
##############################################################################

import requests
import json

from odoo import models, fields
from datetime import date
from odoo.exceptions import UserError

# import logging
# Get the logger
# _logger = logging.getLogger(__name__)


class Partner(models.Model):
    _inherit = "res.partner"

    okpo = fields.Char("OKPO", size=14)
    kpp = fields.Char("KPP", size=9)

    # Add a new column to the res.partner model, by default partners are not
    # instructors
    def button_input_inn(self):
        for rec in self:
            akdd = self.env.user.company_id.dadata_api_key
            if not akdd:
                raise UserError(
                    (
                        "Please input api key dadata.ru on the page: "
                        "Settings > Invoicing"
                    )
                )
            headers = {
                "Content-Type": "application/json",
                "Accept": "application/json",
                "Authorization": "Token %s" % akdd,
            }
            inn = rec.vat
            if not (inn):
                raise UserError(("Please input INN"))
            data = '{ "query": "%s" }' % inn
            response = requests.post(
                "https://suggestions.dadata.ru/"
                "suggestions/api/4_1/rs/findById/party",
                headers=headers,
                data=data,
            )
            if response.status_code != 200:
                tl = []
                for k, v in json.loads(response.text).items():
                    tl.append(k + ": " + v)
                text = "\n".join(tl)

                raise UserError(
                    "HTTP status code:" + str(response.status_code) + "\n" + text
                )
            try:
                rec.name = json.loads(response.text)["suggestions"][0]["value"]
            except:
                raise UserError(("Organization not found.\nPlease check TIN"))
            try:
                rec.kpp = json.loads(response.text)["suggestions"][0]["data"]["kpp"]
            except:
                pass
            rec.okpo = json.loads(response.text)["suggestions"][0]["data"]["okpo"]
            # address
            addr_d = json.loads(response.text)["suggestions"][0]["data"]["address"][
                "data"
            ]
            rec.company_registry = json.loads(response.text)["suggestions"][0]["data"][
                "ogrn"
            ]
            country_iso_code = addr_d["country_iso_code"]
            rec.country_id = rec.env["res.country"].search(
                [("code", "=", country_iso_code)]
            )
            rec.zip = addr_d["postal_code"]
            region_iso_code = addr_d["region_iso_code"].split("-")[-1]
            rec.state_id = rec.env["res.country.state"].search(
                [
                    ("code", "=", region_iso_code),
                    ("country_id.code", "=", country_iso_code),
                ],
                limit=1,
            )
            city = []
            if addr_d["area_with_type"]:
                city.append(addr_d["area_with_type"])
            if addr_d["city_with_type"]:
                city.append(addr_d["city_with_type"])
            if addr_d["settlement_with_type"]:
                city.append(addr_d["settlement_with_type"])
            rec.city = ", ".join(city)
            street = []
            if addr_d["street_with_type"]:
                street.append(addr_d["street_with_type"])
            if addr_d["house_type"] and addr_d["house"]:
                street.append(addr_d["house_type"] + " " + addr_d["house"])
            if addr_d["block_type_full"] and addr_d["block"]:
                street.append(addr_d["block_type_full"] + " " + addr_d["block"])
            if addr_d["flat_type"] and addr_d["flat"]:
                street.append(addr_d["flat_type"] + " " + addr_d["flat"])
            rec.street = ", ".join(street)
            egrul = json.loads(response.text)["suggestions"][0]["data"]["address"][
                "data"
            ]["source"]
            state = json.loads(response.text)["suggestions"][0]["data"]["state"]
            dd = (
                "-" * 15
                + date.fromtimestamp(state["actuality_date"] / 1000).isoformat()
                + "-" * 15
            )
            note = dd
            note = (
                note
                + "<br>"
                + date.fromtimestamp(state["actuality_date"] / 1000).isoformat()
                + " — дата актуальности сведений"
            )
            note = (
                note
                + "<br>"
                + date.fromtimestamp(state["registration_date"] / 1000).isoformat()
                + " — дата регистрации"
            )
            if state["status"] == "ACTIVE":
                status = "Действующая"
            elif state["status"] == "LIQUIDATED":
                status = "Ликвидированная"
            else:
                status = state["status"]
            if state["liquidation_date"]:
                liquidation_date = date.fromtimestamp(
                    state["liquidation_date"] / 1000
                ).isoformat()
            else:
                liquidation_date = ""
            note = note + "<br>" + (str(status) + " — статус организации")
            if state["status"] == "LIQUIDATED":
                note = note + "<br>" + (str(liquidation_date) + " — дата ликвидации")
            note = (note + "<br>" + "адрес из ЕГРЮЛ - ") + egrul
            if rec.comment is False:
                rec.comment = note
            elif rec.comment.find(dd) < 0:
                rec.comment = rec.comment + "<br>" + note
            pid = rec.id
            try:
                name = json.loads(response.text)["suggestions"][0]["data"][
                    "management"
                ]["name"]
                function = json.loads(response.text)["suggestions"][0]["data"][
                    "management"
                ]["post"]
                dis = json.loads(response.text)["suggestions"][0]["data"]["management"][
                    "disqualified"
                ]

                if dis is None:
                    comment = dd + "<br>Дисквалификация - отсутсвует<br>" + dd
                elif isinstance(dis, int):
                    comment = (
                        dd
                        + "<br>"
                        + "Дисквалификация - "
                        + date.fromtimestamp(
                            json.loads(response.text)["suggestions"][0]["data"][
                                "management"
                            ]["disqualified"]
                            / 1000
                        ).isoformat()
                        + "<br>"
                        + dd
                    )
                else:
                    comment = (
                        dd
                        + "<br>"
                        + "Дисквалификация - "
                        + str(
                            json.loads(response.text)["suggestions"][0]["data"][
                                "management"
                            ]["disqualified"]
                        )
                        + "<br>"
                        + dd
                    )

                if rec.env["res.partner"].search([("name", "=", name)], limit=1).name:
                    rec.env["res.partner"].search(
                        [("name", "=", name)], limit=1
                    ).name = name
                    rec.env["res.partner"].search(
                        [("name", "=", name)], limit=1
                    ).function = function
                    rec.env["res.partner"].search(
                        [("name", "=", name)], limit=1
                    ).comment = comment.decode("utf")
                    rec.env["res.partner"].search(
                        [("name", "=", name)], limit=1
                    ).parent_id = pid
                else:
                    # _logger.debug(name)
                    maneger = rec.create(
                        {
                            "name": name,
                            "parent_id": pid,
                            "function": function,
                            "comment": comment,
                            "company_type": "person",
                        }
                    )
            except Exception:
                pass
            return True
