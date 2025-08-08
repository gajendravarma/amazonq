from django.urls import path
from . import views

# Web views only
urlpatterns = [
    path('', views.home_view, name='home'),
    path('farms/', views.farm_list_view, name='farm-list'),
    path('farms/<int:pk>/', views.farm_detail_view, name='farm-detail'),
    path('farmer/dashboard/', views.farmer_dashboard_view, name='farmer-dashboard'),
    path('farmer/create-farm/', views.create_farm_view, name='create-farm'),
    path('farmer/edit-farm/', views.edit_farm_view, name='edit-farm'),
]
