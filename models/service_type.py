from odoo import api, fields, models

class ServiceType(models.Model):
    """
    Model quản lý loại/danh mục dịch vụ
    Phục vụ phân loại và quản lý dịch vụ
    """
    _name = 'service.type'
    _description = 'Service Type'
    _order = 'sequence, name'

    name = fields.Char(
        string='Service Type',
        required=True,
        translate=True,
        help='Tên loại dịch vụ (VD: Cloud Service, IT Support, Consulting...)'
    )
    
    code = fields.Char(
        string='Code',
        required=True,
        help='Mã loại dịch vụ (unique)'
    )
    
    description = fields.Text(
        string='Description',
        translate=True,
        help='Mô tả chi tiết loại dịch vụ'
    )
    
    sequence = fields.Integer(
        string='Sequence',
        default=10,
        help='Thứ tự hiển thị'
    )
    
    active = fields.Boolean(
        string='Active',
        default=True,
        help='Loại dịch vụ còn sử dụng không'
    )
    
    color = fields.Integer(
        string='Color Index',
        help='Màu sắc hiển thị trên giao diện'
    )
    
    # Relation
    service_ids = fields.One2many(
        'service.service',
        'service_type_id',
        string='Services',
        help='Các dịch vụ thuộc loại này'
    )
    
    service_count = fields.Integer(
        string='Service Count',
        compute='_compute_service_count',
        help='Số lượng dịch vụ'
    )
    
    @api.depends('service_ids')
    def _compute_service_count(self):
        for record in self:
            record.service_count = len(record.service_ids)
    
    _sql_constraints = [
        ('code_unique', 'UNIQUE(code)', 'Service Type Code must be unique!')
    ]