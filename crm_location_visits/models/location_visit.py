from odoo import models, fields, api
from odoo.exceptions import UserError

def get_google_maps_url(latitude, longitude):
    return "https://maps.google.com?q=%s,%s" % (latitude, longitude)

class LocationVisit(models.Model):
    _name = 'location.visit'
    _description = 'Location Visit'

    name = fields.Char(string='Visit Reference', required=True, copy=False, readonly=True, default=lambda self: ('Draft'))
    user_id = fields.Many2one('res.users', string='Sales Representative', default=lambda self: self.env.user)
    lead_id = fields.Many2one('crm.lead', string='Lead')
    partner_id = fields.Many2one('res.partner', string='Client')
    check_in_time = fields.Datetime(string='Check-in Time', readonly=True)
    check_out_time = fields.Datetime(string='Check-out Time', readonly=True)
    duration = fields.Float(string='Duration', compute='_compute_duration', store=True)
    area = fields.Char(string='Area')
    street = fields.Char(string='Street')
    latitude = fields.Float(string='Latitude', digits=(10, 7), readonly=True)
    longitude = fields.Float(string='Longitude', digits=(10, 7), readonly=True)
    timestamp = fields.Datetime(string='Timestamp', readonly=True)
    feedback = fields.Text(string='Feedback Notes')
    type_of_feedback = fields.Selection([
        ('potential_purchase', 'Potential Purchase'),
        ('needs_perfume', 'Needs Perfume'),
        ('decision_maker_available', 'Decision Maker Available'),
        ('needs_device', 'Needs Device'),
        ('follow_up_visit_required', 'Follow-up Visit Required')
    ], string='Feedback Type')
    line_ids = fields.One2many('location.visit.line', 'visit_id', string='Visit Lines')

    @api.depends('check_in_time', 'check_out_time')
    def _compute_duration(self):
        for record in self:
            if record.check_in_time and record.check_out_time:
                duration = (record.check_out_time - record.check_in_time).total_seconds() / 3600.0
                record.duration = round(duration, 2)
            else:
                record.duration = 0.0

    def action_check_in(self):
        self.ensure_one()
        vals = {
            'check_in_time': fields.Datetime.now(),
        }
        self.action_add_location()
        vals['name'] = self.env['ir.sequence'].next_by_code(self._name)
        self.write(vals)

    def action_add_location(self):
        self.ensure_one()
        res = self.user_id.get_live_location()
        if isinstance(res, dict):
            self.write(res)
        else:
            raise UserError(res)

    def action_check_out(self):
        self.ensure_one()
        if not self.check_in_time:
            raise UserError('You must check in before checking out.')
        self.check_out_time = fields.Datetime.now()

    def action_open_maps(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_url',
            'url': get_google_maps_url(self.latitude, self.longitude),
            'target': 'new'
        }