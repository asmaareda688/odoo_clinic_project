from odoo import models,fields

class Patient(models.Model):
    _name= "patient"
    _description="Patient"

    partner_id = fields.Many2one("res.partner", string="Patient")
    appointment_ids = fields.One2many("appointment","patient_id",string="Appointment Lines")
    prescription_ids =fields.One2many('prescription', 'patient_id', string="Prescription Lines")

    name= fields.Char(related="partner_id.name",store=True,readonly=True)
    phone= fields.Char(related="partner_id.phone",store=True,readonly=True)
    address= fields.Char(related="partner_id.street",store=True,readonly=True)
    age = fields.Char(string="Age")
    date_of_birth= fields.Date(string="Date of Birth")
    gender = fields.Selection([
        ("male","Male"),
        ("female","Female")
    ],string="Gender")
    blood_group= fields.Selection([
        ("a","A"),
        ("b","B"),
        ("ab","AB"),
        ("o","O")
    ],string="Blood Group")
    rh_factor = fields.Selection([
        ("positive","Positive(+)"),
        ("negative","Negative(-)")
    ],string="Rh Factor")


