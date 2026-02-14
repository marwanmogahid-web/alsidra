from odoo import models, fields


class ResUsers(models.Model):
    _inherit = 'res.users'

    live_location_enabled = fields.Boolean(string='Live Location Enabled', default=False)

    def log_live_location(self, geo_info):
        self.ensure_one()
        self.env['live.location.log'].sudo().create({
            'user_id': self.id,
            **geo_info   
        })
        self.live_location_enabled = True
