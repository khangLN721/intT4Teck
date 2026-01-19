from odoo import api, fields, models

class ServiceBusinessTemplate(models.Model):
    """
    Model quản lý mẫu quy trình nghiệp vụ
    Dùng để tạo nhanh business process theo template
    """
    _name = 'service.business.template'
    _description = 'Business Process Template'
    _order = 'sequence, name'

    name = fields.Char(
        string='Template Name',
        required=True,
        translate=True,
        help='Tên mẫu quy trình'
    )
    
    description = fields.Text(
        string='Description',
        translate=True,
        help='Mô tả quy trình nghiệp vụ'
    )
    
    sequence = fields.Integer(
        string='Sequence',
        default=10
    )
    
    active = fields.Boolean(
        string='Active',
        default=True
    )
    
    # Các bước trong quy trình (JSON hoặc One2many)
    step_ids = fields.One2many(
        'service.business.template.step',
        'template_id',
        string='Process Steps',
        help='Các bước trong quy trình'
    )

class ServiceBusinessTemplateStep(models.Model):
    """Các bước trong mẫu quy trình"""
    _name = 'service.business.template.step'
    _description = 'Business Process Template Step'
    _order = 'sequence'
    
    template_id = fields.Many2one(
        'service.business.template',
        required=True,
        ondelete='cascade'
    )
    
    name = fields.Char(
        string='Step Name',
        required=True,
        translate=True
    )
    
    description = fields.Text(
        string='Description',
        translate=True
    )
    
    sequence = fields.Integer(
        string='Sequence',
        default=10
    )
    
    task_template_id = fields.Many2one(
        'service.task.template',
        string='Task Template',
        help='Mẫu task cho bước này'
    )