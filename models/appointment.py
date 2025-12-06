from odoo import models, fields, api

class Appointment(models.Model):
    _name="appointment"
    _description ="Appointment"


    patient_id = fields.Many2one("patient",string="Patient")
    doctor_id = fields.Many2one("doctor" , string="Doctor")
    name = fields.Char(string='Appointment', compute="_compute_name", store=True)

    @api.depends('patient_id', 'appointment_datetime')
    def _compute_name(self):
        for record in self:
            if record.patient_id and record.appointment_datetime:
                record.name = f"{record.patient_id.display_name} - {record.appointment_datetime}"
            else:
                record.name="UnNamed Appointment"

    appointment_datetime = fields.Datetime(string="Appointment Time",required=True)
    duration= fields.Integer(string="Duration(minutes)",default=30)
    state= fields.Selection([
        ("scheduled","Scheduled"),
        ("confirmed","Confirmed"),
        ("done","Done"),
        ("cancelled","Cancelled")
    ],default="scheduled")

    visit_type = fields.Selection(
        [("consultation","Consultation"),
         ("emergency","Emergency"),
         ("follow_up","Follow Up")])

    notes= fields.Text(string="Notes")

    prescription_ids = fields.One2many("prescription","appointment_id",string="Prescriptions" )
