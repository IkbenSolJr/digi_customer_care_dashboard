odoo.define('digi_customer_care.dashboard', function (require) {
    "use strict";
    
    var AbstractAction = require('web.AbstractAction');
    var core = require('web.core');
    var rpc = require('web.rpc');
    var QWeb = core.qweb;
    
    var CustomerCareDashboard = AbstractAction.extend({
        template: 'dashboard_template',
        
        events: {
            'click #btn-filter': '_onClickFilter',
        },
        
        /**
         * @override
         */
        start: function () {
            var self = this;
            return this._super.apply(this, arguments).then(function () {
                self._initializeYearSelector();
                self._loadDashboardData();
                self._setDefaultFilters();
            });
        },
        
        /**
         * Khởi tạo lựa chọn năm trong bộ lọc
         * @private
         */
        _initializeYearSelector: function () {
            var currentYear = new Date().getFullYear();
            var $yearSelect = this.$('#select-year');
            $yearSelect.empty();
            
            // Hiển thị 5 năm gần nhất
            for (var i = currentYear - 2; i <= currentYear + 2; i++) {
                $yearSelect.append($('<option>', {
                    value: i,
                    text: i
                }));
            }
            
            // Chọn năm hiện tại
            $yearSelect.val(currentYear);
        },
        
        /**
         * Đặt giá trị mặc định cho bộ lọc
         * @private
         */
        _setDefaultFilters: function () {
            // Xác định quý hiện tại
            var currentMonth = new Date().getMonth() + 1; // getMonth() trả về 0-11
            var currentQuarter;
            
            if (currentMonth <= 3) {
                currentQuarter = 'Q1';
            } else if (currentMonth <= 6) {
                currentQuarter = 'Q2';
            } else if (currentMonth <= 9) {
                currentQuarter = 'Q3';
            } else {
                currentQuarter = 'Q4';
            }
            
            this.$('#select-quarter').val(currentQuarter);
        },
        
        /**
         * Tải dữ liệu bảng điều khiển từ server
         * @private
         */
        _loadDashboardData: function () {
            var self = this;
            var quarter = this.$('#select-quarter').val();
            var year = parseInt(this.$('#select-year').val(), 10);
            
            return rpc.query({
                model: 'digi.customer.care.dashboard',
                method: 'get_metrics',
                args: [quarter, year]
            }).then(function (result) {
                self._renderDashboard(result);
            });
        },
        
        /**
         * Hiển thị dữ liệu lên dashboard
         * @private
         */
        _renderDashboard: function (data) {
            // Cập nhật các KPI
            this.$('#total-customers').text(data.total_customers);
            this.$('#completed').text(data.completed);
            this.$('#completion-rate').text(data.completion_rate + '%');
            this.$('#overdue').text(data.overdue);
            
            // Cập nhật thống kê phòng ban
            this.$('#dept-training').text(data.dept_stats.training);
            this.$('#dept-english').text(data.dept_stats.english);
            this.$('#dept-document').text(data.dept_stats.document);
            
            // Xóa và cập nhật danh sách khu vực quan trọng
            var $criticalList = this.$('#dashboard-critical');
            $criticalList.empty();
            
            // Thêm các khu vực quan trọng vào danh sách
            if (data.critical_areas.length > 0) {
                _.each(data.critical_areas, function (area) {
                    var $item = $('<li class="list-group-item d-flex justify-content-between align-items-center">')
                        .text(area.label)
                        .append($('<span class="badge badge-primary badge-pill">')
                            .text(area.value + '%'));
                    $criticalList.append($item);
                });
            } else {
                $criticalList.append($('<li class="list-group-item text-center">').text('Không có khu vực cần chú ý'));
            }
        },
        
        /**
         * Xử lý sự kiện khi nhấp vào nút lọc
         * @private
         */
        _onClickFilter: function (ev) {
            ev.preventDefault();
            this._loadDashboardData();
        },
    });
    
    core.action_registry.add('customer_care_dashboard', CustomerCareDashboard);
    
    return CustomerCareDashboard;
}); 