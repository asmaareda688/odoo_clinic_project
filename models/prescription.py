from odoo import models, fields

class Prescription(models.Model):
    _name="prescription"
    _description = "Prescription"

    patient_id = fields.Many2one("patient", string="Patient",required = True)
    doctor_id = fields.Many2one("doctor", string="Doctor", required=True)
    prescription_line_ids = fields.One2many("prescription.line", "prescription_id")
    date= fields.Date(default=fields.date.today())
    governorate = fields.Char(string="Governorate")
    general_health = fields.Selection(
        [
            ("good", "Good"),
            ("average", "Average"),
            ("bad", "Bad"),
        ],
        string="General Health",
    )
    appointment_id = fields.Many2one("appointment",string="Appointment Number")
    notes = fields.Text(string="Notes")
