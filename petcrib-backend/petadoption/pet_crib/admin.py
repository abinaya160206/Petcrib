from django.contrib import admin
from .models import Pet, Volunteer, Donation, Adoption, ContactMessage


@admin.register(Pet)
class PetAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "pet_type", "breed", "age", "available")
    list_filter = ("pet_type", "available")
    search_fields = ("name", "breed")
    list_editable = ("available",)


@admin.register(Volunteer)
class VolunteerAdmin(admin.ModelAdmin):
    list_display = ("id", "first_name", "last_name", "email", "skills", "created_at")
    list_filter = ("skills", "created_at")
    search_fields = ("first_name", "last_name", "email")


@admin.register(Donation)
class DonationAdmin(admin.ModelAdmin):
    list_display = ("id", "full_name", "email", "amount", "payment_method", "created_at")
    list_filter = ("created_at",)
    search_fields = ("full_name", "email")


@admin.register(Adoption)
class AdoptionAdmin(admin.ModelAdmin):
    list_display = ("id", "pet", "name", "email", "phone", "applied_at")
    list_filter = ("applied_at", "pet")
    search_fields = ("name", "email", "pet__name")


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "email", "subject", "created_at")
    list_filter = ("created_at", "subject")
    search_fields = ("name", "email", "subject")