from django.contrib import admin
from .models import FarmAnalytics, ProductAnalytics, SalesReport, CustomerBehavior, PopularProducts

@admin.register(FarmAnalytics)
class FarmAnalyticsAdmin(admin.ModelAdmin):
    list_display = ('farm', 'total_sales', 'total_orders', 'total_customers', 'last_updated')
    search_fields = ('farm__name',)
    readonly_fields = ('last_updated',)

@admin.register(ProductAnalytics)
class ProductAnalyticsAdmin(admin.ModelAdmin):
    list_display = ('product', 'total_views', 'total_sales', 'total_revenue', 'last_updated')
    search_fields = ('product__name',)
    readonly_fields = ('last_updated',)

@admin.register(SalesReport)
class SalesReportAdmin(admin.ModelAdmin):
    list_display = ('farm', 'report_type', 'report_date', 'total_sales', 'total_orders')
    list_filter = ('report_type', 'report_date')
    search_fields = ('farm__name',)

@admin.register(CustomerBehavior)
class CustomerBehaviorAdmin(admin.ModelAdmin):
    list_display = ('customer', 'product', 'action', 'timestamp')
    list_filter = ('action', 'timestamp')
    search_fields = ('customer__email', 'product__name')

@admin.register(PopularProducts)
class PopularProductsAdmin(admin.ModelAdmin):
    list_display = ('product', 'view_count', 'purchase_count', 'popularity_score', 'last_updated')
    search_fields = ('product__name',)
    readonly_fields = ('last_updated',)
