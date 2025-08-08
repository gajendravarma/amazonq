from django.db import models
from django.conf import settings
from farms.models import Farm
from products.models import Product
from orders.models import Order

class FarmAnalytics(models.Model):
    farm = models.OneToOneField(Farm, on_delete=models.CASCADE, related_name='analytics')
    total_sales = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    total_orders = models.PositiveIntegerField(default=0)
    total_customers = models.PositiveIntegerField(default=0)
    average_order_value = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total_products = models.PositiveIntegerField(default=0)
    last_updated = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Analytics - {self.farm.name}"

class ProductAnalytics(models.Model):
    product = models.OneToOneField(Product, on_delete=models.CASCADE, related_name='analytics')
    total_views = models.PositiveIntegerField(default=0)
    total_sales = models.PositiveIntegerField(default=0)
    total_revenue = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    conversion_rate = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    last_updated = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Analytics - {self.product.name}"

class SalesReport(models.Model):
    REPORT_TYPES = (
        ('daily', 'Daily'),
        ('weekly', 'Weekly'),
        ('monthly', 'Monthly'),
        ('yearly', 'Yearly'),
    )
    
    farm = models.ForeignKey(Farm, on_delete=models.CASCADE, related_name='sales_reports')
    report_type = models.CharField(max_length=10, choices=REPORT_TYPES)
    report_date = models.DateField()
    total_sales = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    total_orders = models.PositiveIntegerField(default=0)
    total_customers = models.PositiveIntegerField(default=0)
    average_order_value = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ('farm', 'report_type', 'report_date')
    
    def __str__(self):
        return f"{self.farm.name} - {self.report_type} - {self.report_date}"

class CustomerBehavior(models.Model):
    customer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='behavior')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    action = models.CharField(max_length=20, choices=[
        ('view', 'Product View'),
        ('add_to_cart', 'Add to Cart'),
        ('remove_from_cart', 'Remove from Cart'),
        ('purchase', 'Purchase'),
        ('review', 'Review'),
    ])
    timestamp = models.DateTimeField(auto_now_add=True)
    session_id = models.CharField(max_length=100, blank=True)
    
    def __str__(self):
        return f"{self.customer.email} - {self.action} - {self.product.name}"

class PopularProducts(models.Model):
    product = models.OneToOneField(Product, on_delete=models.CASCADE, related_name='popularity')
    view_count = models.PositiveIntegerField(default=0)
    purchase_count = models.PositiveIntegerField(default=0)
    wishlist_count = models.PositiveIntegerField(default=0)
    popularity_score = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    last_updated = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Popularity - {self.product.name}"
    
    def calculate_popularity_score(self):
        # Simple popularity algorithm
        self.popularity_score = (
            self.view_count * 0.1 +
            self.purchase_count * 1.0 +
            self.wishlist_count * 0.3
        )
        self.save()
