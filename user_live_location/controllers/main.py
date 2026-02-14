import logging
from odoo import http, _
from odoo.http import request
from odoo.exceptions import UserError


_logger = logging.getLogger(__name__)

class UserLiveLocationController(http.Controller):
    @http.route('/live_location/enable', type="jsonrpc", auth="user")
    def enable_live_location(self, latitude=False, longitude=False):
        user = request.env.user
        geo_ip_response = self._get_geoip_response(
                                                  latitude=latitude,
                                                  longitude=longitude,
                                                  )

        user.log_live_location(geo_ip_response)
        return {
            'enabled': True,
        }

    @http.route('/live_location/disable', type="jsonrpc", auth="user")
    def disable_live_location(self, latitude=False, longitude=False):
        user = request.env.user
        user.live_location_enabled = False
        return {
            'enabled': False,
        }

    @http.route('/live_location/state', type="jsonrpc", auth="user")
    def live_location_state(self):
        user = request.env.user
        return {
            'enabled': user.live_location_enabled,
        }

    @http.route('/live_location/error', type="jsonrpc", auth="user")
    def live_location_error(self):
        raise UserError("Access to location is required please allow the permission.")

    @staticmethod
    def _get_geoip_response(latitude=False, longitude=False):
        response = {}

        if latitude and longitude:
            geo_obj = request.env['base.geocoder']
            location_request = geo_obj._call_openstreetmap_reverse(latitude, longitude)
            if location_request and location_request.get('display_name'):
                location = location_request.get('display_name')
            else:
                location = _('Unknown')
        else:
            city = request.geoip.city.name
            country = request.geoip.country.name
            if city and country:
                location = f"{city}, {country}"
            else:
                location = _('Unknown')

        response.update({
            'location': location,
            'latitude': latitude or request.geoip.location.latitude or False,
            'longitude': longitude or request.geoip.location.longitude or False,
            'ip_address': request.geoip.ip,
            'browser': request.httprequest.user_agent.browser,
        })

        return response