from django.db import models
from django.conf import settings
from django.urls import reverse

class Farm(models.Model):
    FARM_TYPES = (
        ('organic', 'Organic'),
        ('conventional', 'Conventional'),
        ('hydroponic', 'Hydroponic'),
        ('greenhouse', 'Greenhouse'),
    )
    
    owner = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='farm')
    name = models.CharField(max_length=200)
    description = models.TextField()
    farm_type = models.CharField(max_length=20, choices=FARM_TYPES, default='conventional')
    address = models.TextField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    postal_code = models.CharField(max_length=10)
    country = models.CharField(max_length=100, default='India')
    latitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    established_year = models.IntegerField(blank=True, null=True)
    farm_size = models.DecimalField(max_digits=10, decimal_places=2, help_text="Size in acres")
    phone_number = models.CharField(max_length=15)
    email = models.EmailField(blank=True)
    website = models.URLField(blank=True)
    is_verified = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.name
    
    def get_absolute_url(self):
        return reverse('farm-detail', kwargs={'pk': self.pk})
    
    @property
    def average_rating(self):
        reviews = self.reviews.all()
        if reviews:
            return sum([review.rating for review in reviews]) / len(reviews)
        return 0

class FarmImage(models.Model):
    farm = models.ForeignKey(Farm, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='farm_images/')
    caption = models.CharField(max_length=200, blank=True)
    is_primary = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.farm.name} - Image"

class FarmCertification(models.Model):
    CERTIFICATION_TYPES = (
        ('organic', 'Organic Certification'),
        ('fair_trade', 'Fair Trade'),
        ('gmp', 'Good Manufacturing Practice'),
        ('iso', 'ISO Certification'),
        ('haccp', 'HACCP'),
    )
    
    farm = models.ForeignKey(Farm, on_delete=models.CASCADE, related_name='certifications')
    certification_type = models.CharField(max_length=20, choices=CERTIFICATION_TYPES)
    certification_body = models.CharField(max_length=200)
    certificate_number = models.CharField(max_length=100)
    issue_date = models.DateField()
    expiry_date = models.DateField()
    certificate_file = models.FileField(upload_to='certificates/', blank=True)
    is_verified = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.farm.name} - {self.get_certification_type_display()}"

class FarmReview(models.Model):
    farm = models.ForeignKey(Farm, on_delete=models.CASCADE, related_name='reviews')
    customer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    rating = models.IntegerField(choices=[(i, i) for i in range(1, 6)])
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ('farm', 'customer')
    
    def __str__(self):
        return f"{self.farm.name} - {self.rating} stars"
