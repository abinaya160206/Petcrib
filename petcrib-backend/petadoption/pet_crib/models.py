from django.db import models
from django.contrib.auth.models import User


class Pet(models.Model):
    name = models.CharField(max_length=100)
    age = models.CharField(max_length=100)
    pet_type = models.CharField(max_length=100)
    breed = models.CharField(max_length=100)
    description = models.TextField()
    available = models.BooleanField(default=True)
    image = models.ImageField(upload_to='pets/', blank=True, null=True)

    adopted_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    def __str__(self):
        return self.name


# 🔹 NEW MODEL FOR VOLUNTEERS
class Volunteer(models.Model):
    SKILL_CHOICES = [
        ('DOG_WALK', 'Dog Walking'),
        ('CAT_CARE', 'Cat Care'),
        ('CLEAN', 'Cleaning'),
        ('EVENTS', 'Events'),
        ('TRANSPORT', 'Transport'),
    ]

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone_number = models.CharField(max_length=15, blank=True)
    skills = models.CharField(max_length=20, choices=SKILL_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
#  NEW MODEL FOR adoptionfrom
class Adoption(models.Model):
    pet = models.ForeignKey(Pet, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    housing = models.CharField(max_length=100, blank=True, null=True)
    yard = models.CharField(max_length=10, blank=True, null=True)
    experience = models.TextField(blank=True, null=True)
    hours_alone = models.IntegerField(default=0)
    applied_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} → {self.pet.name}"
    
#  NEW MODEL FOR donation
class Donation(models.Model):
    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    amount = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    payment_method = models.CharField(max_length=20, default='other')
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name
    
#  NEW MODEL FOR donation
class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=50)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name