from django.urls import path
from . import views

# API endpoints only
urlpatterns = [
    path('users/', views.UserListCreateView.as_view(), name='api-user-list-create'),
    path('users/<int:pk>/', views.UserDetailView.as_view(), name='api-user-detail'),
    path('profile/', views.user_profile, name='api-user-profile'),
]
