from django import forms
from .models import Farm, FarmImage, FarmCertification, FarmReview

class FarmForm(forms.ModelForm):
    class Meta:
        model = Farm
        fields = [
            'name', 'description', 'farm_type', 'address', 'city', 'state',
            'postal_code', 'country', 'established_year', 'farm_size',
            'phone_number', 'email', 'website'
        ]
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
            'address': forms.Textarea(attrs={'rows': 3}),
            'established_year': forms.NumberInput(attrs={'min': 1900, 'max': 2024}),
            'farm_size': forms.NumberInput(attrs={'step': '0.01'}),
        }

class FarmImageForm(forms.ModelForm):
    class Meta:
        model = FarmImage
        fields = ['image', 'caption', 'is_primary']

class FarmCertificationForm(forms.ModelForm):
    class Meta:
        model = FarmCertification
        fields = [
            'certification_type', 'certification_body', 'certificate_number',
            'issue_date', 'expiry_date', 'certificate_file'
        ]
        widgets = {
            'issue_date': forms.DateInput(attrs={'type': 'date'}),
            'expiry_date': forms.DateInput(attrs={'type': 'date'}),
        }

class FarmReviewForm(forms.ModelForm):
    class Meta:
        model = FarmReview
        fields = ['rating', 'comment']
        widgets = {
            'rating': forms.Select(choices=[(i, i) for i in range(1, 6)]),
            'comment': forms.Textarea(attrs={'rows': 4}),
        }
