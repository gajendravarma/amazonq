from django.contrib import admin
from .models import Payment, FarmerPayout, PaymentSettings

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('transaction_id', 'order', 'payment_method', 'payment_status', 'amount', 'created_at')
    list_filter = ('payment_method', 'payment_status', 'created_at')
    search_fields = ('transaction_id', 'order__order_number')
    readonly_fields = ('transaction_id', 'created_at', 'updated_at')

@admin.register(FarmerPayout)
class FarmerPayoutAdmin(admin.ModelAdmin):
    list_display = ('farmer', 'amount', 'net_amount', 'payout_status', 'created_at')
    list_filter = ('payout_status', 'created_at')
    search_fields = ('farmer__email', 'transaction_reference')

@admin.register(PaymentSettings)
class PaymentSettingsAdmin(admin.ModelAdmin):
    list_display = ('farmer', 'bank_name', 'account_number', 'is_verified')
    list_filter = ('is_verified',)
    search_fields = ('farmer__email', 'bank_name')
