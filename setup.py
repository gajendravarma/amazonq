#!/usr/bin/env python3
"""
Setup script for Farmer E-commerce Django Application
This script helps set up the development environment
"""

import os
import sys
import subprocess

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"\n🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error in {description}: {e}")
        print(f"Output: {e.output}")
        return False

def main():
    print("🌱 Setting up Farmer E-commerce Application")
    print("=" * 50)
    
    # Check if we're in a virtual environment
    if not hasattr(sys, 'real_prefix') and not (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
        print("⚠️  Warning: You're not in a virtual environment!")
        response = input("Do you want to continue? (y/N): ")
        if response.lower() != 'y':
            print("Please create and activate a virtual environment first:")
            print("python -m venv farmer_env")
            print("source farmer_env/bin/activate  # On Linux/Mac")
            print("farmer_env\\Scripts\\activate     # On Windows")
            return
    
    # Install requirements
    if not run_command("pip install -r requirements.txt", "Installing Python packages"):
        return
    
    # Create necessary directories
    directories = [
        'logs',
        'media',
        'media/avatars',
        'media/farm_images',
        'media/product_images',
        'media/certificates',
        'static',
        'staticfiles'
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"📁 Created directory: {directory}")
    
    # Create .env file if it doesn't exist
    if not os.path.exists('.env'):
        env_content = """# Django Settings
SECRET_KEY=django-insecure-change-this-in-production
DEBUG=True

# Database Settings
DB_NAME=farmer_ecommerce
DB_USER=postgres
DB_PASSWORD=password
DB_HOST=localhost
DB_PORT=5432

# Redis Settings
REDIS_URL=redis://localhost:6379

# Email Settings (for development)
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend

# Stripe Settings (add your keys)
STRIPE_PUBLISHABLE_KEY=pk_test_your_key_here
STRIPE_SECRET_KEY=sk_test_your_key_here

# AWS Settings (optional)
AWS_ACCESS_KEY_ID=
AWS_SECRET_ACCESS_KEY=
AWS_STORAGE_BUCKET_NAME=
AWS_S3_REGION_NAME=us-east-1
"""
        with open('.env', 'w') as f:
            f.write(env_content)
        print("📝 Created .env file with default settings")
    
    # Run Django commands
    commands = [
        ("python manage.py makemigrations", "Creating database migrations"),
        ("python manage.py migrate", "Applying database migrations"),
        ("python manage.py collectstatic --noinput", "Collecting static files"),
    ]
    
    for command, description in commands:
        if not run_command(command, description):
            return
    
    # Create superuser prompt
    print("\n👤 Would you like to create a superuser account?")
    response = input("Create superuser? (y/N): ")
    if response.lower() == 'y':
        run_command("python manage.py createsuperuser", "Creating superuser")
    
    print("\n🎉 Setup completed successfully!")
    print("\nNext steps:")
    print("1. Update the .env file with your actual database and API credentials")
    print("2. Start the development server: python manage.py runserver")
    print("3. Visit http://127.0.0.1:8000 to see your application")
    print("4. Admin panel: http://127.0.0.1:8000/admin")
    
    print("\n📚 Additional setup for production:")
    print("- Set up PostgreSQL database")
    print("- Configure Redis for caching and Celery")
    print("- Set up email backend (SMTP)")
    print("- Configure AWS S3 for file storage")
    print("- Set up Stripe for payments")

if __name__ == "__main__":
    main()
