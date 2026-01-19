from odoo import api, fields, models

class ServiceTaskTemplate(models.Model):
    """
    Model quản lý mẫu công việc
    Dùng để tạo nhanh task theo template
    """
    _name = 'service.task.template'
    _description = 'Service Task Template'
    _order = 'sequence, name'

    name = fields.Char(
        string='Template Name',
        required=True,
        translate=True,
        help='Tên mẫu công việc'
    )
    
    description = fields.Text(
        string='Description',
        translate=True,
        help='Mô tả công việc mẫu'
    )
    
    sequence = fields.Integer(
        string='Sequence',
        default=10,
        help='Thứ tự ưu tiên'
    )
    
    priority = fields.Selection([
        ('0', 'Low'),
        ('1', 'Normal'),
        ('2', 'High'),
        ('3', 'Urgent')
    ], string='Default Priority', default='1',
       help='Mức ưu tiên mặc định')
    
    estimated_hours = fields.Float(
        string='Estimated Hours',
        help='Thời gian ước tính (giờ)'
    )
    
    active = fields.Boolean(
        string='Active',
        default=True
    )
    
    # Có thể gán cho business process không
    business_process_ids = fields.Many2many(
        'service.business',
        string='Related Business Processes',
        help='Các quy trình nghiệp vụ sử dụng mẫu này'
    )