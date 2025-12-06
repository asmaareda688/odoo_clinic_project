from odoo import models, fields

class Receptionist(models.Model):
    _name = "receptionist"
    _description="Receptionist"
    user_id = fields.Many2one("res.users", string="Receptionist User",required =True)

    name = fields.Char(required=True)
    phone = fields.Char(required=True)
    email = fields.Char()
    gender = fields.Selection([
        ("male","Male"),
        ("female","Female")
    ])
    shift= fields.Selection([
        ("morning","Morning"),
        ("evening","Evening")
    ])
    desk_number = fields.Char()
    on_duty = fields.Boolean()

