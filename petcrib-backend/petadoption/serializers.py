from rest_framework import serializers
from .models import Pet,Donation

class PetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pet
        fields = '_all_'

class DonationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Donation
        fields = '__all__'