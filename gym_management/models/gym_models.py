from odoo import models, fields, api
from odoo.exceptions import ValidationError
from datetime import datetime

class GymMember(models.Model):
    _inherit = 'res.partner' # وراثة من العملاء القياسي في أودو

    is_gym_member = fields.Boolean(string="Is Gym Member", default=True)
    member_id_code = fields.Char(string="Member ID", readonly=True, copy=False)

    # البيانات الطبية والجسمانية
    id_or_passport = fields.Binary(string="ID / Passport")
    medical_notes = fields.Html(string="Medical Notes")
    emergency_contact = fields.Char(string="Emergency Contact")
    weight = fields.Float(string="Weight (kg)")
    height = fields.Float(string="Height (cm)")
    bmi = fields.Float(string="BMI", compute="_compute_bmi", store=True)

    # الحالات
    state = fields.Selection([
        ('lead', 'Lead / محتمل'),
        ('active', 'Active / نشط'),
        ('expired', 'Expired / منتهي'),
        ('suspended', 'Suspended / موقوف'),
        ('banned', 'Banned / محظور')
    ], string="Status", default='lead', tracking=True)

    coach_id = fields.Many2one('res.partner', string="Personal Coach", domain="[('is_coach', '=', True)]")

    @api.depends('weight', 'height')
    def _compute_bmi(self):
        for rec in self:
            if rec.height > 0:
                rec.bmi = rec.weight / ((rec.height / 100) ** 2)
            else:
                rec.bmi = 0.0


class GymCoach(models.Model):
    _inherit = 'res.partner' # وراثة أيضاً لبيانات المدربين

    is_coach = fields.Boolean(string="Is Coach", default=False)
    daily_capacity = fields.Integer(string="Daily Capacity (Sessions)", default=8)
    commission_rate = fields.Float(string="Commission Rate (%)", default=10.0)

    # مؤشرات الأداء (KPIs)
    total_sessions_done = fields.Integer(string="Sessions Executed", compute="_compute_coach_kpis")

    def _compute_coach_kpis(self):
        for coach in self:
            # هنا سنربطها لاحقاً بجدول الجلسات
            coach.total_sessions_done = 0
