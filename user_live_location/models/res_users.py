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

    def get_live_location(self):
        self.ensure_one()
        if not self.live_location_enabled:
            return 'Live location tracking is disabled. Please enable it to access live location data.'
        last_log = self.env['live.location.log'].sudo().search([('user_id', '=', self.id)], order='timestamp desc', limit=1)
        return {
            'latitude': last_log.latitude,
            'longitude': last_log.longitude,
            'timestamp': last_log.timestamp,
        } if last_log else 'No location data available. Please re-enable live location tracking.'