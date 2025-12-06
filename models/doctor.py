from odoo import fields ,models

class Doctor(models.Model):
    _name="doctor"
    _description="Doctor"

    partner_id= fields.Many2one("res.partner","Doctor")
    appointment_ids = fields.One2many("appointment","doctor_id")
    name = fields.Char(related="partner_id.name", store=True,readonly=True)
    phone = fields.Char(related="partner_id.phone", store=True,readonly=True)

    specialty = fields.Char(string="Specialty",required=True)
    clinic_address = fields.Char(string="Clinic Address",required=True)
    license_number = fields.Char(string="Medical License Number",required=True)

    def action_view_calendar(self):
        return{
            'name':"Appointments Calendar",
            'type':"ir.actions.act_window",
            'res_model':'appointment',
            'view_mode': 'calendar',
            'domain':[('doctor_id','=','self.id')]
        }