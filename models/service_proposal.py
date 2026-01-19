from odoo import api, fields, models, _
from odoo.exceptions import UserError, AccessError

class ServiceProposal(models.Model):
    """
    Model quản lý đề xuất xử lý dịch vụ
    Yêu cầu phê duyệt từ manager
    """
    _name = 'service.proposal'
    _description = 'Service Proposal'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'create_date desc'

    name = fields.Char(
        string='Proposal Title',
        required=True,
        tracking=True,
        help='Tiêu đề đề xuất'
    )
    
    service_id = fields.Many2one(
        'service.service',
        string='Service',
        required=True,
        ondelete='cascade',
        tracking=True,
        help='Dịch vụ liên quan đến đề xuất'
    )
    
    proposal_type = fields.Selection([
        ('extend', 'Extend Service'),
        ('suspend', 'Suspend Service'),
        ('change_scope', 'Change Scope'),
        ('close', 'Close Service')
    ], string='Proposal Type', required=True, tracking=True,
       help='Loại đề xuất: Gia hạn, Tạm dừng, Thay đổi phạm vi, Đóng dịch vụ')
    
    reason = fields.Text(
        string='Reason',
        required=True,
        help='Lý do đề xuất (bắt buộc)'
    )
    
    state = fields.Selection([
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected')
    ], string='Status', default='draft', required=True, tracking=True,
       help='Trạng thái đề xuất')
    
    requested_by = fields.Many2one(
        'res.users',
        string='Requested By',
        default=lambda self: self.env.user,
        required=True,
        readonly=True,
        help='Người tạo đề xuất'
    )
    
    approved_by = fields.Many2one(
        'res.users',
        string='Approved/Rejected By',
        readonly=True,
        tracking=True,
        help='Người phê duyệt/từ chối'
    )
    
    approval_date = fields.Datetime(
        string='Approval Date',
        readonly=True,
        tracking=True,
        help='Ngày phê duyệt/từ chối'
    )
    
    approval_note = fields.Text(
        string='Approval Note',
        help='Ghi chú khi phê duyệt/từ chối'
    )
    
    # Thông tin bổ sung tùy loại đề xuất
    new_end_date = fields.Date(
        string='New End Date',
        help='Ngày kết thúc mới (cho loại Extend)'
    )
    
    scope_changes = fields.Text(
        string='Scope Changes',
        help='Chi tiết thay đổi phạm vi (cho loại Change Scope)'
    )
    
    @api.model_create_multi
    def create(self, vals_list):
        """Ghi audit log khi tạo đề xuất"""
        records = super(ServiceProposal, self).create(vals_list)
        for record in records:
            record._create_audit_log('create', f'Proposal created: {record.name}')
        return records
    
    def write(self, vals):
        """Ghi audit log khi thay đổi trạng thái"""
        old_state = {rec.id: rec.state for rec in self}
        res = super(ServiceProposal, self).write(vals)
        
        for record in self:
            if 'state' in vals and old_state[record.id] != record.state:
                record._create_audit_log(
                    'state_change',
                    f'Proposal state changed from {old_state[record.id]} to {record.state}'
                )
        
        return res
    
    def _create_audit_log(self, action, description):
        """Tạo audit log cho proposal"""
        self.env['service.audit.log'].create({
            'model': self._name,
            'record_id': self.id,
            'action': action,
            'description': description,
            'user_id': self.env.user.id,
        })
    
    def action_submit(self):
        """Submit đề xuất để chờ phê duyệt"""
        if self.state != 'draft':
            raise UserError(_('Only draft proposals can be submitted.'))
        self.write({'state': 'submitted'})
    
    def action_approve(self):
        """
        Phê duyệt đề xuất
        Chỉ manager mới được phép
        """
        # Kiểm tra quyền manager
        if not self.env.user.has_group('customer_service_management.group_service_manager'):
            raise AccessError(_('Only Service Managers can approve proposals.'))
        
        if self.state != 'submitted':
            raise UserError(_('Only submitted proposals can be approved.'))
        
        self.write({
            'state': 'approved',
            'approved_by': self.env.user.id,
            'approval_date': fields.Datetime.now(),
        })
        
        # Tự động thực hiện action tương ứng với loại đề xuất
        self._execute_approved_action()
    
    def action_reject(self):
        """
        Từ chối đề xuất
        Chỉ manager mới được phép
        """
        # Kiểm tra quyền manager
        if not self.env.user.has_group('customer_service_management.group_service_manager'):
            raise AccessError(_('Only Service Managers can reject proposals.'))
        
        if self.state != 'submitted':
            raise UserError(_('Only submitted proposals can be rejected.'))
        
        self.write({
            'state': 'rejected',
            'approved_by': self.env.user.id,
            'approval_date': fields.Datetime.now(),
        })
    
    def action_reset_to_draft(self):
        """Reset về draft để chỉnh sửa"""
        if self.state not in ['submitted', 'rejected']:
            raise UserError(_('Only submitted or rejected proposals can be reset to draft.'))
        self.write({'state': 'draft'})
    
    def _execute_approved_action(self):
        """
        Thực hiện action tương ứng khi đề xuất được phê duyệt
        """
        for record in self:
            if record.proposal_type == 'extend' and record.new_end_date:
                record.service_id.write({'end_date': record.new_end_date})
            
            elif record.proposal_type == 'suspend':
                if record.service_id.state == 'active':
                    record.service_id.action_suspend()
            
            elif record.proposal_type == 'close':
                if record.service_id.state != 'closed':
                    record.service_id.action_close()
            
            elif record.proposal_type == 'change_scope':
                # Có thể thêm logic cập nhật mô tả hoặc các field khác
                if record.scope_changes:
                    record.service_id.write({
                        'description': (record.service_id.description or '') + 
                                     f'\n\n--- Scope Change ({fields.Date.today()}) ---\n{record.scope_changes}'
                    })
