from django.contrib import admin
from .models import Farm, FarmImage, FarmCertification, FarmReview

class FarmImageInline(admin.TabularInline):
    model = FarmImage
    extra = 1

class FarmCertificationInline(admin.TabularInline):
    model = FarmCertification
    extra = 0

@admin.register(Farm)
class FarmAdmin(admin.ModelAdmin):
    list_display = ('name', 'owner', 'city', 'state', 'farm_type', 'is_verified', 'is_active')
    list_filter = ('farm_type', 'is_verified', 'is_active', 'state', 'created_at')
    search_fields = ('name', 'owner__email', 'city', 'description')
    readonly_fields = ('created_at', 'updated_at')
    inlines = [FarmImageInline, FarmCertificationInline]
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('owner', 'name', 'description', 'farm_type')
        }),
        ('Location', {
            'fields': ('address', 'city', 'state', 'postal_code', 'country', 'latitude', 'longitude')
        }),
        ('Farm Details', {
            'fields': ('established_year', 'farm_size')
        }),
        ('Contact Information', {
            'fields': ('phone_number', 'email', 'website')
        }),
        ('Status', {
            'fields': ('is_verified', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

@admin.register(FarmReview)
class FarmReviewAdmin(admin.ModelAdmin):
    list_display = ('farm', 'customer', 'rating', 'created_at')
    list_filter = ('rating', 'created_at')
    search_fields = ('farm__name', 'customer__email', 'comment')
    readonly_fields = ('created_at',)
