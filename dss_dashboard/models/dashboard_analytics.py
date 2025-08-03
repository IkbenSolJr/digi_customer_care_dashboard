from odoo import models, fields, api
from odoo.exceptions import ValidationError

class DssDashboardAnalytics(models.Model):
    _name = 'dss.dashboard.analytics'
    _description = 'Dashboard Analytics và KPI'
    
    name = fields.Char('Tên Dashboard', required=True)
    
    # KPI tổng quan
    total_customers = fields.Integer('Tổng Khách Hàng', compute='_compute_kpis')
    active_customers = fields.Integer('KH Đang Active', compute='_compute_kpis')  
    granted_visas = fields.Integer('Visa Granted', compute='_compute_kpis')
    pending_interviews = fields.Integer('Đang Chờ PV', compute='_compute_kpis')
    
    # Thống kê theo visa
    visa_482_count = fields.Integer('Visa 482', compute='_compute_visa_stats')
    visa_500_count = fields.Integer('Visa 500', compute='_compute_visa_stats')
    visa_407_count = fields.Integer('Visa 407', compute='_compute_visa_stats')
    canada_count = fields.Integer('Canada WP', compute='_compute_visa_stats')
    
    # Thống kê đào tạo
    vocational_completed = fields.Integer('Hoàn Thành Nghề', compute='_compute_training_stats')
    english_certified = fields.Integer('Có Chứng Chỉ TA', compute='_compute_training_stats')
    job_offer_rate = fields.Float('Tỷ Lệ Có JO (%)', compute='_compute_training_stats')
    
    @api.depends()
    def _compute_kpis(self):
        for record in self:
            customers = self.env['dss.dashboard.customer'].search([])
            record.total_customers = len(customers)
            record.active_customers = len(customers.filtered(lambda x: x.status == 'active'))
            record.granted_visas = len(customers.filtered(lambda x: x.visa_result == 'granted'))
            record.pending_interviews = len(customers.filtered(lambda x: x.interview_status in ['not_scheduled', 'scheduled']))
    
    @api.depends()
    def _compute_visa_stats(self):
        for record in self:
            customers = self.env['dss.dashboard.customer'].search([])
            record.visa_482_count = len(customers.filtered(lambda x: x.visa_type == '482'))
            record.visa_500_count = len(customers.filtered(lambda x: x.visa_type == '500'))
            record.visa_407_count = len(customers.filtered(lambda x: x.visa_type == '407'))
            record.canada_count = len(customers.filtered(lambda x: x.visa_type == 'canada'))
    
    @api.depends()
    def _compute_training_stats(self):
        for record in self:
            customers = self.env['dss.dashboard.customer'].search([])
            record.vocational_completed = len(customers.filtered(lambda x: x.vocational_status == 'completed'))
            record.english_certified = len(customers.filtered(lambda x: x.has_certificate == True))
            total_with_jo = len(customers.filtered(lambda x: x.has_job_offer == True))
            record.job_offer_rate = (total_with_jo / len(customers) * 100) if customers else 0
    
    def action_view_customers_by_visa(self, visa_type):
        """Action để xem khách hàng theo loại visa"""
        return {
            'name': f'Khách Hàng Visa {visa_type}',
            'type': 'ir.actions.act_window',
            'res_model': 'dss.dashboard.customer',
            'view_mode': 'tree,form',
            'domain': [('visa_type', '=', visa_type)],
            'context': {'create': False}
        }
    
    def action_view_pending_interviews(self):
        """Action để xem khách hàng chờ phỏng vấn"""
        return {
            'name': 'Khách Hàng Chờ Phỏng Vấn',
            'type': 'ir.actions.act_window',
            'res_model': 'dss.dashboard.customer',
            'view_mode': 'tree,form',
            'domain': [('interview_status', 'in', ['not_scheduled', 'scheduled'])],
            'context': {'create': False}
        }