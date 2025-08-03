# DSS Dashboard Analytics

Module Dashboard tổng quan cho DSS Customers với các thống kê và phân tích chi tiết.

## Tính năng chính

### 1. Dashboard Tổng Quan
- **KPI Cards**: Hiển thị các chỉ số quan trọng
  - Tổng số khách hàng
  - Khách hàng đang active
  - Visa đã được cấp
  - Khách hàng chờ phỏng vấn

### 2. Phân Tích Theo Loại Visa
- Thống kê phân bố khách hàng theo loại visa:
  - Visa 482
  - Visa 500
  - Visa 407
  - Canada Work Permit

### 3. Thống Kê Đào Tạo
- Theo dõi tiến độ đào tạo nghề
- Thống kê chứng chỉ tiếng Anh
- Tỷ lệ có Job Offer

### 4. Phân Tích Chi Tiết Khách Hàng
- View dạng tree với đầy đủ thông tin
- Filters và grouping theo nhiều tiêu chí
- Pivot và Graph views cho phân tích

## Cài đặt

1. Copy module vào thư mục addons
2. Cập nhật danh sách ứng dụng
3. Cài đặt module "DSS Dashboard Analytics"
4. Cấp quyền cho user groups

## Sử dụng

### Truy cập Dashboard
1. Vào menu **DSS Dashboard** > **Dashboard Tổng Quan**
2. Xem các KPI cards và thống kê
3. Click vào các cards để xem chi tiết

### Phân Tích Khách Hàng
1. Vào menu **DSS Dashboard** > **Phân Tích Khách Hàng**
2. Sử dụng filters để lọc dữ liệu
3. Group by để phân tích theo tiêu chí
4. Chuyển sang Pivot/Graph view để xem biểu đồ

## Cấu trúc Module

```
dss_dashboard/
├── models/
│   ├── dashboard_customer.py    # Model cho customer analytics
│   └── dashboard_analytics.py   # Model cho KPI và thống kê
├── views/
│   ├── dashboard_view.xml       # Dashboard form view
│   ├── customer_analysis_view.xml # Customer tree/search views
│   └── menu.xml                # Menu definitions
├── security/
│   ├── dashboard_security.xml   # Security groups
│   └── ir.model.access.csv     # Access rights
├── data/
│   └── dashboard_data.xml      # Default data
├── static/
│   ├── src/
│   │   ├── css/dashboard.css   # Custom styles
│   │   └── js/dashboard.js     # JavaScript functionality
│   └── description/
└── __manifest__.py
```

## Dependencies

- `base`: Module cơ bản
- `web`: Web framework
- `dsscustomers`: Module khách hàng gốc

## Quyền Truy Cập

- **DSS Dashboard User**: Chỉ xem dashboard
- **DSS Dashboard Manager**: Quản lý đầy đủ
- **System Administrator**: Toàn quyền

## Tùy Chỉnh

### Thêm KPI mới
1. Thêm field trong model `dss.dashboard.analytics`
2. Implement compute method
3. Cập nhật view trong `dashboard_view.xml`

### Thêm Filter mới
1. Thêm filter trong search view
2. Cập nhật domain logic nếu cần

## Troubleshooting

### Dashboard không hiển thị dữ liệu
- Kiểm tra module `dsscustomers` đã được cài đặt
- Kiểm tra quyền truy cập
- Xem log để debug

### Lỗi SQL View
- Chạy lại module để tạo lại SQL view
- Kiểm tra tên bảng `dsscustomers_customer`

## Support

Liên hệ: DSS Education
Email: support@dsseducation.com