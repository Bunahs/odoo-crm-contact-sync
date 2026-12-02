from odoo import models, fields


class ResPartner(models.Model):
    _inherit = "res.partner"

    mobile = fields.Char(string="Mobile")
    event = fields.Char(string="Event")
    event_location = fields.Char(string="Event Location")
