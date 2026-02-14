from odoo import models, fields, api

class LocationVisitLine(models.Model):
    _name = 'location.visit.line'
    _description = 'Location Visit Line'

    visit_id = fields.Many2one('location.visit', string='Location Visit', required=True)
    product_id = fields.Many2one('product.product', string='Product')
    quantity = fields.Float(string='Quantity')
    perfume_type = fields.Char(string='Perfume Type')
    perfume_size = fields.Char(string='Perfume Size')
