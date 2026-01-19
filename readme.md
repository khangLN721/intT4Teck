# Customer Service Management

Module quản lý dịch vụ chăm sóc khách hàng toàn diện cho Odoo 19
---

## 📋 Mục lục

- [Tổng quan](#-tổng-quan)
- [Tính năng chính](#-tính-năng-chính)
- [Cài đặt](#-cài-đặt)
- [Cấu hình](#-cấu-hình)
- [Hướng dẫn sử dụng](#-hướng-dẫn-sử-dụng)
- [Phân quyền](#-phân-quyền)
- [Cấu trúc dữ liệu](#-cấu-trúc-dữ-liệu)
- [Workflow](#-workflow)
---

## 🎯 Tổng quan

**Customer Service Management** là module Odoo giúp doanh nghiệp quản lý toàn bộ quy trình cung cấp dịch vụ cho khách hàng, từ khởi tạo, theo dõi tiến độ, đến phê duyệt các đề xuất thay đổi.

### Giải quyết vấn đề gì?

- ✅ Quản lý tập trung tất cả dịch vụ đang cung cấp cho khách hàng
- ✅ Theo dõi công việc (task) và phân công rõ ràng
- ✅ Quy trình phê duyệt chặt chẽ cho các thay đổi quan trọng
- ✅ Ghi nhận lịch sử đầy đủ (audit log) để truy vết
- ✅ Phân quyền bảo mật theo vai trò người dùng

### Phù hợp với ai?

- 🏢 Công ty cung cấp dịch vụ IT, bảo trì, tư vấn
- 💼 Doanh nghiệp có nhiều hợp đồng dịch vụ dài hạn
- 👥 Team cần phối hợp đa người trên cùng dịch vụ
- 📊 Tổ chức yêu cầu quản trị chặt chẽ và minh bạch

---

## ⭐ Tính năng chính

### 1. **Quản lý Dịch vụ (Services)**
- Tạo và theo dõi dịch vụ theo khách hàng
- Quản lý vòng đời: Draft → Active → Suspended → Closed
- Gán người phụ trách và thiết lập thời gian
- Tích hợp chatter để trao đổi, đính kèm file

### 2. **Quy trình Nghiệp vụ (Business Processes)**
- Định nghĩa các quy trình chuẩn cho từng dịch vụ
- Sắp xếp thứ tự ưu tiên thực hiện
- Kích hoạt/vô hiệu hóa linh hoạt
- Liên kết với tasks để theo dõi tiến độ

### 3. **Quản lý Công việc (Tasks)**
- Phân công task cho từng thành viên
- Theo dõi trạng thái: To Do → In Progress → Done
- Cảnh báo task quá hạn (overdue)
- Gắn task với business process cụ thể

### 4. **Đề xuất & Phê duyệt (Proposals)**
- Yêu cầu phê duyệt cho các hành động quan trọng:
  - Gia hạn dịch vụ (Extend)
  - Tạm dừng dịch vụ (Suspend)
  - Thay đổi phạm vi (Change Scope)
  - Đóng dịch vụ (Close)
- Workflow: Draft → Submitted → Approved/Rejected
- Tự động thực thi hành động sau khi được duyệt
- Ghi chú lý do phê duyệt/từ chối

### 5. **Audit Log (Lịch sử hoạt động)**
- Tự động ghi nhận mọi thay đổi quan trọng
- Theo dõi ai đã làm gì, khi nào
- Không thể chỉnh sửa hoặc xóa (đảm bảo tính toàn vẹn)
- Chỉ Manager có quyền xem

### 6. **Phân quyền Bảo mật**
- **Service User**: Chỉ xem service/task liên quan đến mình
- **Service Manager**: Toàn quyền quản lý + phê duyệt proposals
- Record rules tự động lọc dữ liệu theo quyền

---

## 📦 Cài đặt

### Yêu cầu hệ thống

- Odoo 19.0
- Python 3.10+
- Module phụ thuộc: `base`, `mail`

### Các bước cài đặt

1. **Clone/Download module vào thư mục addons**
```bash
cd /path/to/odoo/addons
git clone <repository-url> customer_service_management
```

2. **Cập nhật danh sách Apps**
- Vào **Settings → General Settings**
- Kích hoạt **Developer Mode**
- Vào **Apps → Update Apps List**

3. **Cài đặt module**
- Tìm kiếm "Customer Service Management"
- Click **Install**

4. **Cấu hình ban đầu**
- Vào **Settings → Users & Companies → Users**
- Gán quyền cho người dùng (xem phần [Phân quyền](#-phân-quyền))

---

## ⚙️ Cấu hình

### Phân quyền người dùng

**Bước 1:** Vào **Settings → Users & Companies → Users**

**Bước 2:** Chọn user cần cấu hình → Tab **Access Rights**

**Bước 3:** Trong phần **Customer Service**, chọn vai trò:

| Vai trò | Mô tả | Quyền hạn |
|---------|-------|-----------|
| **Service User** | Nhân viên thực hiện dịch vụ | Xem/Sửa service và task của mình |
| **Service Manager** | Quản lý dịch vụ | Toàn quyền + phê duyệt proposals |

### Cấu hình Email Notifications (Tùy chọn)

Nếu muốn nhận thông báo qua email khi có proposal mới/được duyệt:

1. Vào **Settings → Technical → Email → Outgoing Mail Servers**
2. Cấu hình SMTP server
3. Trong form Service/Proposal, click **Follow** để theo dõi

---

## 📖 Hướng dẫn sử dụng

### Quy trình cơ bản

#### 1️⃣ Tạo Service mới

**Vai trò:** Service Manager

1. Vào **Customer Service → Services**
2. Click **Create**
3. Điền thông tin:
   - **Service Name**: Tên dịch vụ (VD: "Bảo trì Website XYZ")
   - **Customer**: Chọn khách hàng
   - **Responsible Person**: Người phụ trách chính
   - **Start Date / End Date**: Thời gian dự kiến
4. Click **Save**
5. Thêm mô tả chi tiết trong tab **Description**

#### 2️⃣ Tạo Business Process

**Vai trò:** Service Manager

1. Vào tab **Business Processes** trong form Service
2. Click **Add a line**
3. Nhập:
   - **Name**: Tên quy trình (VD: "Kiểm tra hệ thống hàng tuần")
   - **Sequence**: Thứ tự ưu tiên
   - **Is Active**: Đánh dấu nếu đang áp dụng
4. **Save**

#### 3️⃣ Tạo và phân công Task

**Vai trò:** Service Manager hoặc Service User

1. Vào tab **Tasks** trong form Service
2. Click **Add a line**
3. Điền:
   - **Task Name**: Tên công việc
   - **Assigned To**: Người thực hiện
   - **Business Process**: Chọn quy trình liên quan (nếu có)
   - **Deadline**: Hạn hoàn thành
   - **Priority**: Low/Normal/High/Urgent
4. **Save**

#### 4️⃣ Kích hoạt Service

**Vai trò:** Service Manager

1. Mở form Service ở trạng thái **Draft**
2. Click nút **Activate** trên header
3. Service chuyển sang **Active** và bắt đầu hoạt động

#### 5️⃣ Thực hiện Task

**Vai trò:** Service User (người được assign)

1. Vào **Customer Service → Tasks**
2. Mở task của mình (filter **My Tasks**)
3. Click **Start** → trạng thái chuyển **In Progress**
4. Sau khi hoàn thành, click **Done**

#### 6️⃣ Tạo Proposal (Đề xuất)

**Vai trò:** Service User

**Ví dụ:** Khách hàng muốn gia hạn dịch vụ thêm 6 tháng

1. Vào **Customer Service → Proposals**
2. Click **Create**
3. Điền:
   - **Proposal Title**: "Gia hạn dịch vụ bảo trì Website XYZ"
   - **Service**: Chọn service liên quan
   - **Proposal Type**: **Extend Service**
   - **Reason**: "Khách hàng yêu cầu kéo dài hợp đồng do hiệu quả tốt"
   - **New End Date**: Chọn ngày kết thúc mới
4. Click **Submit** → Proposal chuyển sang **Submitted**, chờ Manager duyệt

#### 7️⃣ Phê duyệt Proposal

**Vai trò:** Service Manager

1. Vào **Customer Service → Proposals**
2. Filter **Submitted** để xem các đề xuất chờ duyệt
3. Mở proposal cần xử lý
4. Đọc kỹ **Reason** và thông tin đề xuất
5. Chọn:
   - **Approve**: Đồng ý → Service sẽ tự động được gia hạn
   - **Reject**: Từ chối → Có thể ghi **Approval Note** để giải thích

#### 8️⃣ Xem Audit Log

**Vai trò:** Service Manager

1. Vào **Customer Service → Audit Logs**
2. Filter theo:
   - **Model**: Chọn service.service / service.task / v.v.
   - **My Actions**: Xem log của chính mình
3. Xem chi tiết từng dòng log: Ai đã làm gì, khi nào

---

## 🔐 Phân quyền

### Service User (Nhân viên)

| Model | Tạo | Đọc | Sửa | Xóa |
|-------|-----|-----|-----|-----|
| **Service** | ❌ | ✅ (của mình) | ❌ | ❌ |
| **Task** | ✅ | ✅ (của mình) | ✅ (của mình) | ❌ |
| **Proposal** | ✅ | ✅ (liên quan) | ✅ (của mình) | ❌ |
| **Audit Log** | ❌ | ❌ | ❌ | ❌ |

**Quy tắc lọc dữ liệu:**
- Chỉ thấy service mà mình là `responsible_user_id` HOẶC có task được assign
- Chỉ thấy task mà mình là `assigned_user_id` HOẶC thuộc service mình phụ trách

### Service Manager (Quản lý)

| Model | Tạo | Đọc | Sửa | Xóa |
|-------|-----|-----|-----|-----|
| **Service** | ✅ | ✅ (tất cả) | ✅ | ✅ |
| **Task** | ✅ | ✅ (tất cả) | ✅ | ✅ |
| **Proposal** | ✅ | ✅ (tất cả) | ✅ | ✅ |
| **Audit Log** | ❌ | ✅ (tất cả) | ❌ | ❌ |

**Quyền đặc biệt:**
- Approve/Reject proposals
- Xem tất cả audit logs
- Thay đổi trạng thái service (Activate/Suspend/Close)

---

## 🗂️ Cấu trúc dữ liệu

### Sơ đồ quan hệ

```
res.partner (Customer)
     |
     | 1:N
     ↓
service.service ──────┐
     |                │
     | 1:N            │ 1:N
     ↓                ↓
service.business   service.proposal
     |
     | 1:N
     ↓
service.task

service.audit.log (ghi nhận log của tất cả models)
```

### Mô tả các Model

#### **service.service**
Quản lý dịch vụ chính

| Field | Type | Mô tả |
|-------|------|-------|
| `name` | Char | Tên dịch vụ |
| `customer_id` | Many2one | Khách hàng |
| `state` | Selection | draft/active/suspended/closed |
| `start_date`, `end_date` | Date | Thời gian dịch vụ |
| `responsible_user_id` | Many2one | Người phụ trách |
| `business_ids` | One2many | Quy trình nghiệp vụ |
| `task_ids` | One2many | Danh sách task |
| `proposal_ids` | One2many | Đề xuất liên quan |

#### **service.business**
Quy trình nghiệp vụ của dịch vụ

| Field | Type | Mô tả |
|-------|------|-------|
| `name` | Char | Tên quy trình |
| `service_id` | Many2one | Dịch vụ liên quan |
| `sequence` | Integer | Thứ tự ưu tiên |
| `is_active` | Boolean | Đang hoạt động? |
| `task_ids` | One2many | Task thuộc quy trình |

#### **service.task**
Công việc cần thực hiện

| Field | Type | Mô tả |
|-------|------|-------|
| `name` | Char | Tên task |
| `service_id` | Many2one | Dịch vụ |
| `business_id` | Many2one | Quy trình nghiệp vụ |
| `assigned_user_id` | Many2one | Người thực hiện |
| `deadline` | Date | Hạn hoàn thành |
| `priority` | Selection | 0-3 (Low→Urgent) |
| `state` | Selection | todo/in_progress/done/cancelled |
| `is_overdue` | Boolean | Quá hạn? (computed) |

#### **service.proposal**
Đề xuất thay đổi dịch vụ

| Field | Type | Mô tả |
|-------|------|-------|
| `name` | Char | Tiêu đề đề xuất |
| `service_id` | Many2one | Dịch vụ |
| `proposal_type` | Selection | extend/suspend/change_scope/close |
| `reason` | Text | Lý do đề xuất |
| `state` | Selection | draft/submitted/approved/rejected |
| `requested_by` | Many2one | Người tạo |
| `approved_by` | Many2one | Người phê duyệt |
| `approval_date` | Datetime | Ngày duyệt |
| `new_end_date` | Date | Ngày kết thúc mới (nếu extend) |
| `scope_changes` | Text | Chi tiết thay đổi (nếu change_scope) |

#### **service.audit.log**
Lịch sử hoạt động

| Field | Type | Mô tả |
|-------|------|-------|
| `model` | Char | Tên model (service.service, v.v.) |
| `record_id` | Integer | ID của record |
| `action` | Char | Loại hành động (create/update/delete...) |
| `description` | Text | Mô tả chi tiết |
| `user_id` | Many2one | Người thực hiện |
| `create_date` | Datetime | Thời gian (auto) |

---

## 🔄 Workflow

### State Transitions

#### Service Workflow
```
┌─────────┐  Activate   ┌────────┐  Suspend    ┌───────────┐
│  Draft  │ ─────────→  │ Active │ ─────────→  │ Suspended │
└─────────┘             └────────┘             └───────────┘
     ↑                       │                       │
     │ Reopen                │ Close                 │ Resume
     │                       ↓                       ↓
     └───────────────── ┌────────┐ ←────────────────┘
                        │ Closed │
                        └────────┘
```

#### Task Workflow
```
┌────────┐  Start  ┌─────────────┐  Done   ┌──────┐
│ To Do  │ ─────→  │ In Progress │ ─────→  │ Done │
└────────┘         └─────────────┘         └──────┘
    ↓                     ↓
    │ Cancel              │ Cancel
    ↓                     ↓
┌───────────┐ ←───────────┘
│ Cancelled │
└───────────┘
    │
    │ Reset
    ↓
┌────────┐
│ To Do  │
└────────┘
```

#### Proposal Workflow
```
┌───────┐  Submit  ┌───────────┐
│ Draft │ ──────→  │ Submitted │
└───────┘          └───────────┘
    ↑                    │
    │                    ├─ Approve ──→ ┌──────────┐ ─→ Auto Execute
    │                    │               │ Approved │
    │                    │               └──────────┘
    │                    │
    │                    └─ Reject  ──→ ┌──────────┐
    │                                    │ Rejected │
    │                                    └──────────┘
    │                                         │
    └─────────────────── Reset ───────────────┘
```

### Auto-execution sau khi Proposal được Approve

| Proposal Type | Hành động tự động |
|---------------|-------------------|
| **Extend** | Cập nhật `service_id.end_date` = `new_end_date` |
| **Suspend** | Gọi `service_id.action_suspend()` |
| **Close** | Gọi `service_id.action_close()` |
| **Change Scope** | Append `scope_changes` vào `service_id.description` |

---

## ❓ FAQ

### 1. Làm sao để User nhìn thấy Service của đồng nghiệp?

**Trả lời:** Theo thiết kế, Service User chỉ thấy service mình phụ trách hoặc có task. Nếu muốn mở rộng, có 2 cách:

**Cách 1:** Gán quyền **Service Manager** cho user đó

**Cách 2:** Tạo task cho user trong service cần xem

**Cách 3 (Nâng cao):** Sửa record rule trong file `security/security.xml`:

**📂 Chỉnh sửa tại:** `customer_service_management/security/security.xml`

```xml
<!-- Thay thế rule hiện tại -->
<record id="service_service_user_rule" model="ir.rule">
    <field name="domain_force">[(1, '=', 1)]</field>  <!-- Cho phép xem tất cả -->
</record>
```

### 2. Có thể tự động tạo Task từ Business Process không?

**Trả lời:** Hiện tại chưa có tính năng này. Bạn cần tạo task thủ công và gắn với Business Process.

**Gợi ý cải tiến:** Thêm button "Generate Tasks" trong form Business Process để tự động tạo tasks theo template.

### 3. Làm sao để nhận email khi Proposal được duyệt?

**Trả lời:** 

1. Cấu hình SMTP trong **Settings → Technical → Email**
2. Vào form Proposal
3. Click button **Follow** (góc trên bên phải)
4. Mỗi khi có cập nhật, bạn sẽ nhận email

### 4. Audit Log có thể xóa được không?

**Trả lời:** **KHÔNG**. Audit Log được thiết kế read-only để đảm bảo tính toàn vẹn của lịch sử. Chỉ superuser/admin có thể xóa qua database (không khuyến khích).

### 5. Có thể tạo nhiều Proposal cho cùng 1 Service không?

**Trả lời:** **CÓ**. Mỗi service có thể có nhiều proposals khác nhau (gia hạn, tạm dừng, v.v.). Tuy nhiên, nên chờ proposal trước được xử lý xong mới tạo proposal mới.

### 6. Task quá hạn có cảnh báo tự động không?

**Trả lời:** Field `is_overdue` tự động tính toán khi `deadline < today` và task chưa done/cancelled. Để nhận cảnh báo email, bạn cần:

1. Cài đặt scheduled action (cron job)
2. Hoặc sử dụng module **project** của Odoo để kế thừa tính năng reminder

**Gợi ý:** Thêm scheduled action chạy hàng ngày để gửi email các task overdue.

### 7. Có thể import dữ liệu từ Excel không?

**Trả lời:** **CÓ**. Odoo hỗ trợ import/export chuẩn:

1. Vào list view (VD: Services)
2. Click **Favorites → Import records**
3. Download template và điền dữ liệu
4. Upload lại file Excel

---

## 🤝 Đóng góp

### Báo lỗi

Nếu phát hiện bug, vui lòng tạo issue với thông tin:
- Phiên bản Odoo
- Các bước tái hiện lỗi
- Screenshot (nếu có)
- Log lỗi

### Đề xuất tính năng

Các tính năng đang cân nhắc thêm:
- [ ] Email notification tự động
- [ ] Dashboard/reporting
- [ ] Template task từ Business Process
- [ ] Integration với module Project
- [ ] Mobile app support
- [ ] Scheduled actions cho task overdue

### Pull Request

1. Fork repository
2. Tạo branch mới (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Tạo Pull Request

---

## 📝 Changelog

### Version 1.0.0 (2025-01-18)
- ✨ Initial release
- ✅ Core features: Service, Task, Business Process, Proposal
- ✅ Audit logging system
- ✅ Role-based access control
- ✅ Approval workflow
- ✅ Integration with Chatter

---
