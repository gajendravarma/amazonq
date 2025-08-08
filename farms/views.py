from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q, Avg
from rest_framework import generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Farm, FarmImage, FarmCertification, FarmReview
from products.models import Product
from .serializers import FarmSerializer, FarmReviewSerializer
from .forms import FarmForm, FarmImageForm

# Web Views
def home_view(request):
    """Homepage with featured farms and products"""
    featured_farms = Farm.objects.filter(is_active=True, is_verified=True)[:6]
    featured_products = Product.objects.filter(
        is_featured=True, 
        is_active=True,
        farm__is_active=True
    )[:8]
    
    context = {
        'featured_farms': featured_farms,
        'featured_products': featured_products,
    }
    return render(request, 'farms/home.html', context)

def farm_list_view(request):
    """List all farms with search and filtering"""
    farms = Farm.objects.filter(is_active=True)
    
    # Search functionality
    search_query = request.GET.get('search')
    if search_query:
        farms = farms.filter(
            Q(name__icontains=search_query) |
            Q(description__icontains=search_query) |
            Q(city__icontains=search_query)
        )
    
    # Filter by farm type
    farm_type = request.GET.get('farm_type')
    if farm_type:
        farms = farms.filter(farm_type=farm_type)
    
    # Filter by city
    city = request.GET.get('city')
    if city:
        farms = farms.filter(city__icontains=city)
    
    # Pagination
    paginator = Paginator(farms, 12)
    page_number = request.GET.get('page')
    farms = paginator.get_page(page_number)
    
    context = {
        'farms': farms,
        'search_query': search_query,
        'farm_types': Farm.FARM_TYPES,
    }
    return render(request, 'farms/farm_list.html', context)

def farm_detail_view(request, pk):
    """Detailed view of a single farm"""
    farm = get_object_or_404(Farm, pk=pk, is_active=True)
    products = farm.products.filter(is_active=True)[:12]
    reviews = farm.reviews.all()[:5]
    
    # Calculate average rating
    avg_rating = reviews.aggregate(Avg('rating'))['rating__avg'] or 0
    
    context = {
        'farm': farm,
        'products': products,
        'reviews': reviews,
        'avg_rating': round(avg_rating, 1),
        'total_reviews': reviews.count(),
    }
    return render(request, 'farms/farm_detail.html', context)

@login_required
def farmer_dashboard_view(request):
    """Dashboard for farmers to manage their farm"""
    if request.user.user_type != 'farmer':
        messages.error(request, 'Access denied. Farmer account required.')
        return redirect('home')
    
    try:
        farm = request.user.farm
    except Farm.DoesNotExist:
        return redirect('create_farm')
    
    # Get farm statistics
    total_products = farm.products.count()
    active_products = farm.products.filter(is_active=True).count()
    total_orders = farm.products.filter(orderitem__isnull=False).count()
    
    context = {
        'farm': farm,
        'total_products': total_products,
        'active_products': active_products,
        'total_orders': total_orders,
    }
    return render(request, 'farms/farmer_dashboard.html', context)

@login_required
def create_farm_view(request):
    """Create a new farm"""
    if request.user.user_type != 'farmer':
        messages.error(request, 'Access denied. Farmer account required.')
        return redirect('home')
    
    if hasattr(request.user, 'farm'):
        messages.info(request, 'You already have a farm registered.')
        return redirect('farmer_dashboard')
    
    if request.method == 'POST':
        form = FarmForm(request.POST, request.FILES)
        if form.is_valid():
            farm = form.save(commit=False)
            farm.owner = request.user
            farm.save()
            messages.success(request, 'Farm created successfully!')
            return redirect('farmer_dashboard')
    else:
        form = FarmForm()
    
    return render(request, 'farms/create_farm.html', {'form': form})

@login_required
def edit_farm_view(request):
    """Edit existing farm"""
    if request.user.user_type != 'farmer':
        messages.error(request, 'Access denied. Farmer account required.')
        return redirect('home')
    
    try:
        farm = request.user.farm
    except Farm.DoesNotExist:
        return redirect('create_farm')
    
    if request.method == 'POST':
        form = FarmForm(request.POST, request.FILES, instance=farm)
        if form.is_valid():
            form.save()
            messages.success(request, 'Farm updated successfully!')
            return redirect('farmer_dashboard')
    else:
        form = FarmForm(instance=farm)
    
    return render(request, 'farms/edit_farm.html', {'form': form, 'farm': farm})

# API Views
class FarmListCreateView(generics.ListCreateAPIView):
    queryset = Farm.objects.filter(is_active=True)
    serializer_class = FarmSerializer
    
    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

class FarmDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Farm.objects.all()
    serializer_class = FarmSerializer
    
    def get_queryset(self):
        if self.request.user.user_type == 'farmer':
            return Farm.objects.filter(owner=self.request.user)
        return Farm.objects.filter(is_active=True)

@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def farm_reviews(request, farm_id):
    farm = get_object_or_404(Farm, id=farm_id)
    
    if request.method == 'GET':
        reviews = farm.reviews.all()
        serializer = FarmReviewSerializer(reviews, many=True)
        return Response(serializer.data)
    
    elif request.method == 'POST':
        if request.user.user_type != 'customer':
            return Response(
                {'error': 'Only customers can leave reviews'}, 
                status=status.HTTP_403_FORBIDDEN
            )
        
        serializer = FarmReviewSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(farm=farm, customer=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def search_farms(request):
    """Search farms by location, name, or type"""
    query = request.GET.get('q', '')
    farm_type = request.GET.get('type', '')
    city = request.GET.get('city', '')
    
    farms = Farm.objects.filter(is_active=True)
    
    if query:
        farms = farms.filter(
            Q(name__icontains=query) |
            Q(description__icontains=query)
        )
    
    if farm_type:
        farms = farms.filter(farm_type=farm_type)
    
    if city:
        farms = farms.filter(city__icontains=city)
    
    serializer = FarmSerializer(farms, many=True)
    return Response(serializer.data)
