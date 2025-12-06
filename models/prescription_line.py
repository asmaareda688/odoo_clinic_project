from odoo import models, fields

class PrescriptionLine(models.Model):
    _name="prescription.line"
    _description="Prescription Line"

    prescription_id = fields.Many2one("prescription")
    medicine= fields.Char(string="Medicine Name")
    dosage = fields.Char(string="Dosage")
    quantity =fields.Char(string="Quantity")
    notes= fields.Text(string="Notes")
