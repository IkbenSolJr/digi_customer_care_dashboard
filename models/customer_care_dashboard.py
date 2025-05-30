# -*- coding: utf-8 -*-

from odoo import models, fields, api
from dateutil.relativedelta import relativedelta


class DigiCustomerCareDashboard(models.TransientModel):
    _name = 'digi.customer.care.dashboard'
    _description = 'Bảng điều khiển chăm sóc khách hàng'

    quarter = fields.Selection([
        ('Q1', 'Quý 1'),
        ('Q2', 'Quý 2'),
        ('Q3', 'Quý 3'),
        ('Q4', 'Quý 4'),
    ], string='Quý', default=lambda self: self._get_default_quarter())
    
    year = fields.Integer(string='Năm', default=lambda self: fields.Date.today().year)
    project_id = fields.Many2one('project.project', string='Dự án')

    def _get_default_quarter(self):
        today = fields.Date.today()
        month = today.month
        if 1 <= month <= 3:
            return 'Q1'
        elif 4 <= month <= 6:
            return 'Q2'
        elif 7 <= month <= 9:
            return 'Q3'
        else:
            return 'Q4'

    @api.model
    def get_metrics(self, quarter=None, year=None):
        if not quarter:
            quarter = self._get_default_quarter()
        if not year:
            year = fields.Date.today().year
        
        # Xác định phạm vi ngày cho quý được chọn
        start_date, end_date = self._get_quarter_date_range(quarter, year)
        
        # Lấy dữ liệu từ các nhiệm vụ (tasks) trong khoảng thời gian
        domain = [
            ('create_date', '>=', start_date),
            ('create_date', '<=', end_date),
        ]
        
        # Nếu có dự án được chọn, thêm vào domain
        if self.project_id:
            domain.append(('project_id', '=', self.project_id.id))
        
        tasks = self.env['project.task'].search(domain)
        total_customers = len(tasks)
        completed_tasks = tasks.filtered(lambda t: t.stage_id.is_closed)
        completed = len(completed_tasks)
        
        # Tính toán tỷ lệ hoàn thành
        completion_rate = 0
        if total_customers > 0:
            completion_rate = round((completed / total_customers) * 100, 2)
        
        # Đếm các trường hợp cảnh báo
        overdue = len(tasks.filtered(lambda t: t.is_overdue))
        stuck = len(tasks.filtered(lambda t: t.is_stuck))
        no_contact = len(tasks.filtered(lambda t: t.is_no_contact))
        
        # Thống kê theo phòng ban
        dept_tasks = {}
        for task in tasks:
            if task.user_id and task.user_id.department_id:
                dept_name = task.user_id.department_id.name.lower()
                if dept_name not in dept_tasks:
                    dept_tasks[dept_name] = 0
                dept_tasks[dept_name] += 1
        
        # Tạo dict với các phòng ban được yêu cầu
        dept_stats = {
            'training': dept_tasks.get('training', 0),
            'english': dept_tasks.get('english', 0),
            'document': dept_tasks.get('document', 0),
        }
        
        # Xác định các khu vực quan trọng dựa trên tỷ lệ nhiệm vụ chưa hoàn thành
        critical_areas = []
        for dept, count in dept_tasks.items():
            dept_completed = len(tasks.filtered(lambda t: t.user_id.department_id.name.lower() == dept and t.stage_id.is_closed))
            if count > 0:
                completion = (dept_completed / count) * 100
                if completion < 50:  # Dưới 50% hoàn thành được coi là khu vực quan trọng
                    critical_areas.append({
                        'label': dept,
                        'value': round(completion, 2)
                    })
        
        # Sắp xếp theo tỷ lệ hoàn thành tăng dần
        critical_areas.sort(key=lambda x: x['value'])
        
        return {
            'total_customers': total_customers,
            'completed': completed,
            'completion_rate': completion_rate,
            'overdue': overdue,
            'stuck': stuck,
            'no_contact': no_contact,
            'dept_stats': dept_stats,
            'critical_areas': critical_areas,
        }
    
    def _get_quarter_date_range(self, quarter, year):
        """Lấy phạm vi ngày bắt đầu và kết thúc của quý"""
        if quarter == 'Q1':
            start = fields.Date.to_date(f'{year}-01-01')
            end = fields.Date.to_date(f'{year}-03-31')
        elif quarter == 'Q2':
            start = fields.Date.to_date(f'{year}-04-01')
            end = fields.Date.to_date(f'{year}-06-30')
        elif quarter == 'Q3':
            start = fields.Date.to_date(f'{year}-07-01')
            end = fields.Date.to_date(f'{year}-09-30')
        else:  # Q4
            start = fields.Date.to_date(f'{year}-10-01')
            end = fields.Date.to_date(f'{year}-12-31')
        
        return start, end 