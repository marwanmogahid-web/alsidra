from datetime import datetime, timedelta
from odoo import models, fields, api

def get_google_maps_url(latitude, longitude):
    return "https://maps.google.com?q=%s,%s" % (latitude, longitude)

class LiveLocationLog(models.Model):
    _name = 'live.location.log'
    _description = 'Live Location Log'

    user_id = fields.Many2one('res.users', string='User', required=True)
    location = fields.Char(required=True)
    ip_address = fields.Char(required=True)
    browser = fields.Char(required=True)
    latitude = fields.Float(string='Latitude', required=True)
    longitude = fields.Float(string='Longitude', required=True)
    timestamp = fields.Datetime(string='Timestamp', default=fields.Datetime.now, required=True)

    def action_open_maps(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_url',
            'url': get_google_maps_url(self.latitude, self.longitude),
            'target': 'new'
        }

    @api.autovacuum
    def _clear_old_logs(self):
        now = datetime.now()
        limit = now - timedelta(hours=1)
        old_logs = self.search([
            ('timestamp', '<', limit)
        ])
        old_logs.unlink()