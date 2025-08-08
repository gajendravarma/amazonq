from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from rest_framework import generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import User, UserProfile
from .serializers import UserSerializer, UserProfileSerializer
from .forms import UserRegistrationForm, UserProfileForm

class UserListCreateView(generics.ListCreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer

class UserDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer

@api_view(['GET', 'PUT'])
@permission_classes([IsAuthenticated])
def user_profile(request):
    try:
        profile = request.user.profile
    except UserProfile.DoesNotExist:
        profile = UserProfile.objects.create(user=request.user)
    
    if request.method == 'GET':
        serializer = UserProfileSerializer(profile)
        return Response(serializer.data)
    
    elif request.method == 'PUT':
        serializer = UserProfileSerializer(profile, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

def register_view(request):
    print(f"DEBUG: Registration view accessed via {request.method} to {request.path}")
    print(f"DEBUG: Full URL: {request.build_absolute_uri()}")
    
    if request.method == 'POST':
        print(f"DEBUG: POST data received: {list(request.POST.keys())}")
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Account created for {username}!')
            return redirect('dashboard')
        else:
            print(f"DEBUG: Form errors: {form.errors}")
    else:
        form = UserRegistrationForm()
    return render(request, 'accounts/register.html', {'form': form})

@login_required
def profile_view(request):
    try:
        profile = request.user.profile
    except UserProfile.DoesNotExist:
        profile = UserProfile.objects.create(user=request.user)
    
    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('profile')
    else:
        form = UserProfileForm(instance=profile)
    
    return render(request, 'accounts/profile.html', {'form': form, 'profile': profile})

@login_required
def dashboard_view(request):
    context = {
        'user': request.user,
        'user_type': request.user.user_type,
    }
    
    if request.user.user_type == 'farmer':
        from farms.models import Farm
        from products.models import Product
        from orders.models import Order
        
        try:
            farm = Farm.objects.get(owner=request.user)
            context['farm'] = farm
            context['products_count'] = Product.objects.filter(farm=farm).count()
            context['orders_count'] = Order.objects.filter(items__product__farm=farm).distinct().count()
        except Farm.DoesNotExist:
            context['farm'] = None
    
    elif request.user.user_type == 'customer':
        from orders.models import Order
        context['orders_count'] = Order.objects.filter(customer=request.user).count()
    
    return render(request, 'accounts/dashboard.html', context)
