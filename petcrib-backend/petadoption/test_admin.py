import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'petadoption.settings')
django.setup()

from django.contrib import admin
from pet_crib.models import Pet, Volunteer, Donation, Adoption, ContactMessage
from pet_crib.admin import PetAdmin, VolunteerAdmin, DonationAdmin, AdoptionAdmin, ContactMessageAdmin

print("Admin classes loaded successfully.")

# Check if registrations are correct
print(f"Pet registered: {admin.site.is_registered(Pet)}")
print(f"Volunteer registered: {admin.site.is_registered(Volunteer)}")
print(f"Donation registered: {admin.site.is_registered(Donation)}")
print(f"Adoption registered: {admin.site.is_registered(Adoption)}")
print(f"ContactMessage registered: {admin.site.is_registered(ContactMessage)}")
