from odoo import models, fields, api, tools
from odoo.exceptions import ValidationError

class DssDashboardCustomer(models.Model):
    _name = 'dss.dashboard.customer'
    _description = 'Dashboard Analytics cho DSS Customers'
    _auto = False  # Đây là computed view, không tạo bảng thực

    # Thông tin cơ bản
    customer_id = fields.Many2one('res.partner', string='Khách Hàng')
    mskh = fields.Char('Mã Số KH')
    customer_name = fields.Char('Tên Khách Hàng')
    visa_type = fields.Selection([
        ('482', 'Visa 482'),
        ('500', 'Visa 500'), 
        ('407', 'Visa 407'),
        ('186', 'Visa 186'),
        ('canada', 'Canada Work Permit'),
        ('other', 'Khác')
    ], string='Loại Visa')
    
    status = fields.Selection([
        ('active', 'Đang Active'),
        ('granted', 'Visa Granted'),
        ('processing', 'Đang Xử Lý'),
        ('thanh_ly', 'Thanh Lý'),
        ('tam_hoan', 'Tạm Hoãn')
    ], string='Trạng Thái')
    
    consultant = fields.Many2one('hr.employee', string='Cố Vấn Viên')
    contract_date = fields.Date('Ngày Ký HĐ')
    months_signed = fields.Integer('Số Tháng Đã Ký')
    
    # Thông tin đào tạo nghề
    vocational_status = fields.Selection([
        ('not_started', 'Chưa Bắt Đầu'),
        ('in_progress', 'Đang Học'),
        ('completed', 'Hoàn Thành'),
        ('waiting_class', 'Chờ Lớp')
    ], string='Tình Trạng Đào Tạo Nghề')
    
    profession_contract = fields.Char('Nghề Theo HĐ')
    profession_current = fields.Char('Nghề Hiện Tại')
    
    # Thông tin tiếng Anh
    english_level = fields.Selection([
        ('beginner', 'Beginner'),
        ('foundation', 'Foundation'), 
        ('intermediate', 'Intermediate'),
        ('communication', 'Communication'),
        ('interview', 'Interview'),
        ('pte1', 'PTE-1'),
        ('pte2', 'PTE-2'),
        ('ielts1', 'IELTS-1'),
        ('ielts2', 'IELTS-2')
    ], string='Trình Độ TA Hiện Tại')
    
    pte_score = fields.Float('Điểm PTE')
    ielts_score = fields.Float('Điểm IELTS')
    has_certificate = fields.Boolean('Có Chứng Chỉ')
    
    # Tiến độ hồ sơ
    document_status = fields.Selection([
        ('not_started', 'Chưa Bắt Đầu'),
        ('collecting', 'Đang Thu Thập'),
        ('processing', 'Đang Xử Lý'),
        ('completed', 'Hoàn Thành'),
        ('submitted', 'Đã Nộp')
    ], string='Tình Trạng Hồ Sơ')
    
    has_job_offer = fields.Boolean('Có Job Offer')
    interview_status = fields.Selection([
        ('not_scheduled', 'Chưa Lên Lịch'),
        ('scheduled', 'Đã Lên Lịch'),  
        ('completed', 'Đã Phỏng Vấn'),
        ('passed', 'Đậu PV'),
        ('failed', 'Rớt PV')
    ], string='Tình Trạng Phỏng Vấn')
    
    visa_submitted = fields.Boolean('Đã Nộp Visa')
    visa_result = fields.Selection([
        ('pending', 'Đang Chờ'),
        ('granted', 'Granted'),
        ('refused', 'Refused')
    ], string='Kết Quả Visa')
    
    def init(self):
        """Tạo SQL view cho dashboard analytics"""
        tools.drop_view_if_exists(self.env.cr, self._table)
        self.env.cr.execute(f"""
            CREATE OR REPLACE VIEW {self._table} AS (
                SELECT 
                    ROW_NUMBER() OVER() as id,
                    c.id as customer_id,
                    c.mskh,
                    c.name as customer_name,
                    c.visa_type,
                    c.status,
                    c.consultant_id as consultant,
                    c.contract_date,
                    c.months_signed,
                    c.vocational_status,
                    c.profession_contract,
                    c.profession_current,
                    c.english_level,
                    c.pte_score,
                    c.ielts_score,
                    c.has_certificate,
                    c.document_status,
                    c.has_job_offer,
                    c.interview_status,
                    c.visa_submitted,
                    c.visa_result
                FROM dsscustomers_customer c
                WHERE c.active = true
            )
        """)