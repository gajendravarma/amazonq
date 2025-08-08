from django.contrib import admin
from .models import Order, OrderItem, Cart, CartItem, DeliveryZone, OrderTracking

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ('total_price',)

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('order_number', 'customer', 'status', 'total_amount', 'order_date')
    list_filter = ('status', 'delivery_method', 'is_paid', 'order_date')
    search_fields = ('order_number', 'customer__email')
    readonly_fields = ('order_number', 'order_date', 'created_at', 'updated_at')
    inlines = [OrderItemInline]

@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ('customer', 'total_items', 'total_price', 'updated_at')
    search_fields = ('customer__email',)

@admin.register(DeliveryZone)
class DeliveryZoneAdmin(admin.ModelAdmin):
    list_display = ('farm', 'name', 'delivery_fee', 'minimum_order', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('farm__name', 'name')

@admin.register(OrderTracking)
class OrderTrackingAdmin(admin.ModelAdmin):
    list_display = ('order', 'status', 'timestamp')
    list_filter = ('status', 'timestamp')
    search_fields = ('order__order_number',)
