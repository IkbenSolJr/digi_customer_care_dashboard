odoo.define('dss_dashboard.dashboard', function (require) {
    "use strict";

    var AbstractAction = require('web.AbstractAction');
    var core = require('web.core');
    var QWeb = core.qweb;

    var DssDashboard = AbstractAction.extend({
        template: 'DssDashboard',
        
        init: function (parent, action) {
            this._super.apply(this, arguments);
            this.action = action;
        },
        
        start: function () {
            var self = this;
            return this._super.apply(this, arguments).then(function () {
                self._initDashboard();
            });
        },
        
        _initDashboard: function () {
            // Khởi tạo dashboard
            this._loadDashboardData();
        },
        
        _loadDashboardData: function () {
            var self = this;
            // Load dữ liệu dashboard từ server
            this._rpc({
                route: '/dss_dashboard/get_data',
                params: {},
            }).then(function (data) {
                self._updateDashboard(data);
            });
        },
        
        _updateDashboard: function (data) {
            // Cập nhật giao diện dashboard với dữ liệu mới
            if (data && data.kpis) {
                this._updateKPIs(data.kpis);
            }
        },
        
        _updateKPIs: function (kpis) {
            // Cập nhật các KPI cards
            var self = this;
            Object.keys(kpis).forEach(function (key) {
                var element = self.$el.find('[data-kpi="' + key + '"]');
                if (element.length) {
                    element.text(kpis[key]);
                }
            });
        },
        
        _onRefresh: function () {
            // Refresh dashboard data
            this._loadDashboardData();
        },
        
        events: {
            'click .dashboard-card': '_onCardClick',
            'click .refresh-btn': '_onRefresh',
        },
        
        _onCardClick: function (ev) {
            var cardType = $(ev.currentTarget).data('type');
            if (cardType) {
                this._navigateToDetail(cardType);
            }
        },
        
        _navigateToDetail: function (type) {
            // Navigate to detail view based on card type
            var action = {
                type: 'ir.actions.act_window',
                res_model: 'dss.dashboard.customer',
                view_mode: 'tree,form',
                target: 'current',
                context: {
                    'search_default_' + type: 1
                }
            };
            this.do_action(action);
        },
    });

    core.action_registry.add('dss_dashboard', DssDashboard);

    return DssDashboard;
});