#!/usr/bin/env python3
"""
Script to create sample data for the Farmer E-commerce application
"""

import os
import sys
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'farmer_ecommerce.settings')
django.setup()

from django.contrib.auth import get_user_model
from farms.models import Farm, FarmCertification
from products.models import Category, Product
from decimal import Decimal

User = get_user_model()

def create_sample_data():
    print("Creating sample data...")
    
    # Create sample farmers
    farmer1 = User.objects.create_user(
        username='farmer1',
        email='farmer1@example.com',
        password='farmer123',
        first_name='John',
        last_name='Smith',
        user_type='farmer',
        phone_number='+91-9876543210',
        city='Bangalore',
        state='Karnataka'
    )
    
    farmer2 = User.objects.create_user(
        username='farmer2',
        email='farmer2@example.com',
        password='farmer123',
        first_name='Mary',
        last_name='Johnson',
        user_type='farmer',
        phone_number='+91-9876543211',
        city='Pune',
        state='Maharashtra'
    )
    
    # Create sample customers
    customer1 = User.objects.create_user(
        username='customer1',
        email='customer1@example.com',
        password='customer123',
        first_name='Alice',
        last_name='Brown',
        user_type='customer',
        phone_number='+91-9876543212',
        city='Mumbai',
        state='Maharashtra'
    )
    
    print("✅ Created sample users")
    
    # Create sample farms
    farm1 = Farm.objects.create(
        owner=farmer1,
        name="Green Valley Organic Farm",
        description="A certified organic farm specializing in fresh vegetables and fruits. We use sustainable farming practices and no chemical pesticides.",
        farm_type='organic',
        address="123 Farm Road, Green Valley",
        city="Bangalore",
        state="Karnataka",
        postal_code="560001",
        country="India",
        established_year=2015,
        farm_size=Decimal('25.5'),
        phone_number="+91-9876543210",
        email="info@greenvalley.com",
        website="https://greenvalley.com",
        is_verified=True,
        is_active=True
    )
    
    farm2 = Farm.objects.create(
        owner=farmer2,
        name="Sunshine Dairy Farm",
        description="Family-owned dairy farm producing fresh milk, cheese, and other dairy products. Our cows are grass-fed and well-cared for.",
        farm_type='conventional',
        address="456 Dairy Lane, Sunshine Hills",
        city="Pune",
        state="Maharashtra",
        postal_code="411001",
        country="India",
        established_year=2010,
        farm_size=Decimal('40.0'),
        phone_number="+91-9876543211",
        email="info@sunshinedairy.com",
        is_verified=True,
        is_active=True
    )
    
    print("✅ Created sample farms")
    
    # Create farm certifications
    FarmCertification.objects.create(
        farm=farm1,
        certification_type='organic',
        certification_body='India Organic Certification Agency',
        certificate_number='ORG-2023-001',
        issue_date='2023-01-15',
        expiry_date='2026-01-15',
        is_verified=True
    )
    
    print("✅ Created farm certifications")
    
    # Create product categories
    vegetables = Category.objects.create(
        name="Vegetables",
        description="Fresh organic and conventional vegetables",
        is_active=True
    )
    
    fruits = Category.objects.create(
        name="Fruits",
        description="Seasonal fresh fruits",
        is_active=True
    )
    
    dairy = Category.objects.create(
        name="Dairy Products",
        description="Fresh milk, cheese, and dairy products",
        is_active=True
    )
    
    grains = Category.objects.create(
        name="Grains & Cereals",
        description="Rice, wheat, and other grains",
        is_active=True
    )
    
    print("✅ Created product categories")
    
    # Create sample products for farm1
    products_farm1 = [
        {
            'name': 'Organic Tomatoes',
            'description': 'Fresh, juicy organic tomatoes grown without pesticides. Perfect for salads and cooking.',
            'price': Decimal('80.00'),
            'unit': 'kg',
            'stock_quantity': 100,
            'category': vegetables,
            'is_organic': True,
            'is_featured': True
        },
        {
            'name': 'Organic Carrots',
            'description': 'Sweet and crunchy organic carrots, rich in vitamins and minerals.',
            'price': Decimal('60.00'),
            'unit': 'kg',
            'stock_quantity': 75,
            'category': vegetables,
            'is_organic': True
        },
        {
            'name': 'Organic Spinach',
            'description': 'Fresh green spinach leaves, perfect for healthy meals.',
            'price': Decimal('40.00'),
            'unit': 'bunch',
            'stock_quantity': 50,
            'category': vegetables,
            'is_organic': True
        },
        {
            'name': 'Organic Apples',
            'description': 'Crisp and sweet organic apples, great for snacking.',
            'price': Decimal('120.00'),
            'unit': 'kg',
            'stock_quantity': 80,
            'category': fruits,
            'is_organic': True,
            'is_featured': True
        },
        {
            'name': 'Organic Bananas',
            'description': 'Ripe organic bananas, naturally sweet and nutritious.',
            'price': Decimal('50.00'),
            'unit': 'dozen',
            'stock_quantity': 60,
            'category': fruits,
            'is_organic': True
        }
    ]
    
    for product_data in products_farm1:
        Product.objects.create(
            farm=farm1,
            **product_data,
            availability_status='available',
            is_active=True
        )
    
    # Create sample products for farm2
    products_farm2 = [
        {
            'name': 'Fresh Cow Milk',
            'description': 'Pure, fresh cow milk from grass-fed cows. Rich in calcium and proteins.',
            'price': Decimal('45.00'),
            'unit': 'liter',
            'stock_quantity': 200,
            'category': dairy,
            'is_featured': True
        },
        {
            'name': 'Homemade Butter',
            'description': 'Creamy homemade butter made from fresh cream.',
            'price': Decimal('180.00'),
            'unit': 'kg',
            'stock_quantity': 30,
            'category': dairy
        },
        {
            'name': 'Fresh Paneer',
            'description': 'Soft and fresh paneer made daily from pure milk.',
            'price': Decimal('200.00'),
            'unit': 'kg',
            'stock_quantity': 25,
            'category': dairy,
            'is_featured': True
        },
        {
            'name': 'Greek Yogurt',
            'description': 'Thick and creamy Greek yogurt, rich in probiotics.',
            'price': Decimal('80.00'),
            'unit': 'kg',
            'stock_quantity': 40,
            'category': dairy
        }
    ]
    
    for product_data in products_farm2:
        Product.objects.create(
            farm=farm2,
            **product_data,
            availability_status='available',
            is_active=True
        )
    
    print("✅ Created sample products")
    
    print("\n🎉 Sample data created successfully!")
    print("\nYou can now:")
    print("1. Visit http://localhost:8000 to see the homepage")
    print("2. Visit http://localhost:8000/admin to access admin panel")
    print("   - Username: admin")
    print("   - Password: admin123")
    print("3. Login as farmer:")
    print("   - Email: farmer1@example.com or farmer2@example.com")
    print("   - Password: farmer123")
    print("4. Login as customer:")
    print("   - Email: customer1@example.com")
    print("   - Password: customer123")

if __name__ == '__main__':
    create_sample_data()
