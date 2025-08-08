from django.urls import path
from . import views

# API endpoints only
urlpatterns = [
    path('farms/', views.FarmListCreateView.as_view(), name='api-farm-list'),
    path('farms/<int:pk>/', views.FarmDetailView.as_view(), name='api-farm-detail'),
    path('farms/<int:farm_id>/reviews/', views.farm_reviews, name='api-farm-reviews'),
    path('farms/search/', views.search_farms, name='api-farm-search'),
]
