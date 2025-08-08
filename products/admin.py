from django.contrib import admin
from .models import Category, Product, ProductImage, ProductReview, ProductVariant, Wishlist

class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_active', 'created_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('name', 'description')

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'farm', 'category', 'price', 'unit', 'stock_quantity', 'is_active')
    list_filter = ('category', 'farm__farm_type', 'is_organic', 'is_featured', 'is_active', 'created_at')
    search_fields = ('name', 'description', 'farm__name')
    inlines = [ProductImageInline]
    readonly_fields = ('created_at', 'updated_at')

@admin.register(ProductReview)
class ProductReviewAdmin(admin.ModelAdmin):
    list_display = ('product', 'customer', 'rating', 'created_at')
    list_filter = ('rating', 'created_at')
    search_fields = ('product__name', 'customer__email')

@admin.register(ProductVariant)
class ProductVariantAdmin(admin.ModelAdmin):
    list_display = ('product', 'name', 'price_modifier', 'stock_quantity', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('product__name', 'name', 'sku')

@admin.register(Wishlist)
class WishlistAdmin(admin.ModelAdmin):
    list_display = ('customer', 'product', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('customer__email', 'product__name')
