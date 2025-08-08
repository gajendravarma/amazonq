from django.urls import path
from . import views

# API endpoints only
urlpatterns = [
    # Add product API endpoints here when needed
    path('products/', views.product_list, name='api-product-list'),
]
