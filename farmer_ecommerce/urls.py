from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Web views (main site)
    path('', include('farms.urls')),  # Homepage and farm views (web)
    path('accounts/', include('accounts.urls')),  # Custom account views (web)
    path('accounts/', include('allauth.urls')),  # Django allauth URLs
    path('products/', include('products.urls')),  # Product web views
    
    # API endpoints
    path('api/auth/', include('accounts.api_urls')),  # API endpoints for accounts
    path('api/', include('farms.api_urls')),  # API endpoints for farms
    path('api/', include('products.api_urls')),  # API endpoints for products
    path('api/', include('orders.api_urls')),  # API endpoints for orders
    path('api/', include('payments.api_urls')),  # API endpoints for payments
    path('api/', include('analytics.api_urls')),  # API endpoints for analytics
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
