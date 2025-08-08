# 🌱 Farmer E-Commerce Platform

A comprehensive Django-based e-commerce platform connecting local farmers directly with customers. This platform enables farmers to showcase their products and customers to purchase fresh, local produce online.

## 🚀 Features

### For Farmers
- **Farm Profile Management**: Create and manage detailed farm profiles
- **Product Catalog**: Add and manage product listings with images and descriptions
- **Dashboard**: View sales analytics, orders, and farm statistics
- **Verification System**: Get verified as a legitimate farmer
- **Direct Customer Communication**: Connect directly with customers

### For Customers
- **Browse Farms**: Discover local farms and their specialties
- **Product Search**: Find specific products with advanced filtering
- **Farm Reviews**: Read and write reviews for farms
- **User Dashboard**: Manage orders, wishlist, and profile
- **Responsive Design**: Seamless experience across all devices

### For Administrators
- **Complete Admin Panel**: Manage users, farms, products, and orders
- **Verification Management**: Approve farmer registrations and verifications
- **Analytics Dashboard**: View platform statistics and insights
- **Content Management**: Manage categories, featured content, and site settings

## 🛠 Technology Stack

- **Backend**: Django 4.2, Django REST Framework
- **Database**: SQLite (development), PostgreSQL (production ready)
- **Frontend**: Bootstrap 5, HTML5, CSS3, JavaScript
- **Authentication**: Django Allauth
- **Admin Interface**: Django Admin with custom configurations
- **File Handling**: Django's built-in file handling system

## 📦 Installation & Setup

### Prerequisites
- Python 3.8+
- pip (Python package manager)
- Git

### Quick Start

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd farmer_ecommerce
   ```

2. **Create virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create superuser**
   ```bash
   python manage.py createsuperuser
   ```

6. **Load sample data (optional)**
   ```bash
   python manage.py loaddata sample_data.json
   ```

7. **Start development server**
   ```bash
   python manage.py runserver
   ```

8. **Access the application**
   - Homepage: http://localhost:8000/
   - Admin Panel: http://localhost:8000/admin/

## 🔑 Default Credentials

### Admin Access
- **Username**: `admin`
- **Password**: `admin123`

### Sample Farmer Accounts
- **Email**: `farmer1@example.com` | **Password**: `farmer123`
- **Email**: `farmer2@example.com` | **Password**: `farmer123`

### Sample Customer Account
- **Email**: `customer1@example.com` | **Password**: `customer123`

## 🌐 URL Structure

### Web Interface
- `/` - Homepage
- `/farms/` - Browse farms
- `/farms/<id>/` - Farm details
- `/accounts/register/` - User registration
- `/accounts/login/` - User login
- `/accounts/dashboard/` - User dashboard
- `/admin/` - Admin panel

### API Endpoints
- `/api/farms/` - Farm API
- `/api/auth/users/` - User management API
- `/api/products/` - Product API
- `/api/orders/` - Order management API

## 📊 Sample Data

The platform comes with pre-loaded sample data including:

### Farms
- **Green Valley Organic Farm** (Bangalore, Karnataka) - Organic vegetables and fruits
- **Sunshine Dairy Farm** (Pune, Maharashtra) - Fresh dairy products

### Products
- Organic vegetables (tomatoes, carrots, spinach)
- Fresh fruits (apples, bananas)
- Dairy products (milk, butter, paneer, yogurt)

### Categories
- Vegetables, Fruits, Dairy Products, Grains & Cereals

## 🔧 Development

### Project Structure
```
farmer_ecommerce/
├── accounts/          # User management and authentication
├── farms/            # Farm profiles and management
├── products/         # Product catalog
├── orders/           # Order processing
├── payments/         # Payment handling
├── analytics/        # Analytics and reporting
├── templates/        # HTML templates
├── static/          # CSS, JS, images
├── media/           # User uploaded files
└── manage.py        # Django management script
```

### Key Models
- **User**: Extended user model with farmer/customer types
- **Farm**: Farm profiles with location and details
- **Product**: Product catalog with pricing and inventory
- **Order**: Order management system
- **Review**: Customer reviews and ratings

## 🚀 Deployment

### Environment Variables
Create a `.env` file with:
```
DEBUG=False
SECRET_KEY=your-secret-key
DATABASE_URL=your-database-url
ALLOWED_HOSTS=your-domain.com
```

### Production Checklist
- [ ] Set `DEBUG=False`
- [ ] Configure production database (PostgreSQL)
- [ ] Set up static file serving
- [ ] Configure email backend
- [ ] Set up SSL/HTTPS
- [ ] Configure domain and allowed hosts

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

For support and questions:
- Create an issue on GitHub
- Check the documentation
- Review the sample data and examples

## 🎯 Roadmap

### Upcoming Features
- [ ] Shopping cart and checkout system
- [ ] Payment gateway integration (Stripe/PayPal)
- [ ] Email notifications
- [ ] Advanced search and filtering
- [ ] Mobile app (React Native/Flutter)
- [ ] Multi-language support
- [ ] Inventory management
- [ ] Delivery tracking
- [ ] Farmer analytics dashboard

---

**Built with ❤️ for connecting farmers and customers directly**
# amazonq
