from rest_framework import serializers
from .models import Farm, FarmImage, FarmCertification, FarmReview
from accounts.serializers import UserSerializer

class FarmImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = FarmImage
        fields = '__all__'

class FarmCertificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = FarmCertification
        fields = '__all__'

class FarmReviewSerializer(serializers.ModelSerializer):
    customer = UserSerializer(read_only=True)
    
    class Meta:
        model = FarmReview
        fields = '__all__'
        read_only_fields = ('farm', 'customer')

class FarmSerializer(serializers.ModelSerializer):
    owner = UserSerializer(read_only=True)
    images = FarmImageSerializer(many=True, read_only=True)
    certifications = FarmCertificationSerializer(many=True, read_only=True)
    reviews = FarmReviewSerializer(many=True, read_only=True)
    average_rating = serializers.ReadOnlyField()
    
    class Meta:
        model = Farm
        fields = '__all__'
        read_only_fields = ('owner', 'is_verified', 'created_at', 'updated_at')
