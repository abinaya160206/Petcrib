from django.urls import path
from .views import pet_list, adopt_pet, signup, user_login, volunteer_register, donation_create, contact_message, update_profile, get_profile_stats

urlpatterns = [
    path('pets/', pet_list, name='pet_list'),
    path('adopt/', adopt_pet, name='adopt_pet'),
    path('signup/', signup, name='signup'),
    path('login/', user_login, name='login'),
    path('register/',volunteer_register, name='volunteer_register'),
    path('donation/', donation_create, name='donation'),
    path("contact/", contact_message, name="contact"),
    path('update-profile/', update_profile, name='update_profile'),
    path('profile-stats/', get_profile_stats, name='get_profile_stats'),
]