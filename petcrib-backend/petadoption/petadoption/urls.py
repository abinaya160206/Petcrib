from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import TemplateView

urlpatterns = [
    path('admin/', admin.site.urls),

    # --- API endpoints ---
    path('api/', include('pet_crib.urls')),
    
    # --- Frontend pages ---
    # Home Page
    path('', TemplateView.as_view(template_name="homepage/home.html"), name='home'),

    # Auth (Login/Signup)
    path('login/', TemplateView.as_view(template_name="auth/login.html"), name='login'),
    path('signup/', TemplateView.as_view(template_name="auth/signup.html"), name='signup'),

    # Adoption
    path('adopt/', TemplateView.as_view(template_name="adoption/adopt.html"), name='adopt'),
    path('adopt/form/', TemplateView.as_view(template_name="adoption/adoptionform.html"), name='adoption_form'),
    path('donate/', TemplateView.as_view(template_name="adoption/donation.html"), name='donation'),

    # Volunteer & Others
    path('volunteer/', TemplateView.as_view(template_name="volunteer/volunteer.html"), name='volunteer'),
    path('contact/', TemplateView.as_view(template_name="volunteer/contact.html"), name='contact'),
    path('wellness/', TemplateView.as_view(template_name="volunteer/wellness.html"), name='wellness'),
    path('reviews/', TemplateView.as_view(template_name="volunteer/Review.html"), name='reviews'),
    path('dashboard/', TemplateView.as_view(template_name="homepage/dashboard.html"), name='dashboard'),
]

# --- Serve media files in development ---
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)