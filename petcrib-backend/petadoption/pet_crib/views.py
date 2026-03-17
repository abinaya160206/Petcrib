from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from .models import Pet, Volunteer,Adoption,Donation,ContactMessage
import json


# ---------------- PET LIST ----------------
def pet_list(request):
    pets = list(
        Pet.objects.filter(available=True).values(
            'id',
            'name',
            'age',
            'pet_type',
            'breed',
            'description',
            'available',
            'image'
        )
    )

    for pet in pets:
        if pet['image']:
            pet['image'] = request.build_absolute_uri('/media/' + pet['image'])

    return JsonResponse(pets, safe=False)


# ---------------- ADOPT PET ----------------
@csrf_exempt
def adopt_pet(request):
    if request.method != "POST":
        return JsonResponse(
            {"status": "error", "message": "POST method required"},
            status=405
        )

    try:
        data = json.loads(request.body)

        pet_id = data.get("pet_id")
        name = data.get("name")
        email = data.get("email")
        phone = data.get("phone")
        housing = data.get("housing")
        yard = data.get("yard")
        experience = data.get("experience")
        hours_alone = data.get("hours_alone", 0)

        # 🔒 Basic validation
        if not all([pet_id, name, email, phone]):
            return JsonResponse({
                "status": "error",
                "message": "All fields are required"
            }, status=400)

        # 🔍 Check if pet exists & is available
        pet = Pet.objects.filter(id=pet_id, available=True).first()
        if not pet:
            return JsonResponse({
                "status": "error",
                "message": "Pet not available or does not exist"
            }, status=404)

        # 💾 Save adoption
        Adoption.objects.create(
            pet=pet,
            name=name,
            email=email,
            phone=phone,
            housing=housing,
            yard=yard,
            experience=experience,
            hours_alone=hours_alone
        )

        # 🔐 Mark pet as unavailable
        pet.available = False
        pet.save()

        return JsonResponse({
            "status": "success",
            "message": "Adoption request submitted 🐶"
        })

    except json.JSONDecodeError:
        return JsonResponse({
            "status": "error",
            "message": "Invalid JSON data"
        }, status=400)

    except Exception as e:
        return JsonResponse({
            "status": "error",
            "message": str(e)
        }, status=500)


# ---------------- SIGNUP ----------------
@csrf_exempt
def signup(request):
    if request.method != "POST":
        return JsonResponse({"message": "POST method required"}, status=405)

    data = json.loads(request.body)
    email = data.get("email")
    password = data.get("password")
    fullname = data.get("fullname", "")

    if not email or not password:
        return JsonResponse({
            "status": "error",
            "message": "Email and password required"
        }, status=400)

    if User.objects.filter(username=email).exists():
        return JsonResponse({
            "status": "error",
            "message": "User already exists"
        })

    # Split fullname into first and last name
    name_parts = fullname.split(' ', 1)
    first_name = name_parts[0] if name_parts else ""
    last_name = name_parts[1] if len(name_parts) > 1 else ""

    user = User.objects.create_user(
        username=email,
        email=email,
        password=password,
        first_name=first_name,
        last_name=last_name
    )

    return JsonResponse({
        "status": "success",
        "message": "User registered successfully",
        "user": {
            "email": user.email,
            "username": user.username,
            "first_name": user.first_name,
            "last_name": user.last_name
        }
    })


# ---------------- LOGIN ----------------
@csrf_exempt
def user_login(request):
    if request.method != "POST":
        return JsonResponse({
            "message": "Please use POST method for login"
        }, status=405)

    data = json.loads(request.body)
    email = data.get("email")
    password = data.get("password")

    user = authenticate(username=email, password=password)

    if user:
        return JsonResponse({
            "status": "success",
            "message": "Login successful",
            "user": {
                "email": user.email,
                "username": user.username,
                "first_name": user.first_name,
                "last_name": user.last_name
            }
        })

    return JsonResponse({
        "status": "error",
        "message": "Invalid email or password"
    }, status=400)


# ---------------- PROFILE UPDATE ----------------
@csrf_exempt
def update_profile(request):
    if request.method != "POST":
        return JsonResponse({"status": "error", "message": "POST method required"}, status=405)

    try:
        data = json.loads(request.body)
        email = data.get("email")
        new_name = data.get("name")
        
        if not email:
            return JsonResponse({"status": "error", "message": "User email required"}, status=400)

        user = User.objects.filter(username=email).first()
        if not user:
            return JsonResponse({"status": "error", "message": "User not found"}, status=404)

        if new_name:
            name_parts = new_name.split(' ', 1)
            user.first_name = name_parts[0]
            user.last_name = name_parts[1] if len(name_parts) > 1 else ""
        
        # We don't update username/email here for simplicity in this flow, 
        # but could if needed.
        user.save()

        return JsonResponse({
            "status": "success",
            "message": "Profile updated successfully",
            "user": {
                "email": user.email,
                "first_name": user.first_name,
                "last_name": user.last_name
            }
        })

    except Exception as e:
        return JsonResponse({"status": "error", "message": str(e)}, status=500)


# ---------------- DASHBOARD STATS ----------------
def get_profile_stats(request):
    email = request.GET.get("email")
    if not email:
        return JsonResponse({"status": "error", "message": "Email parameter required"}, status=400)

    # Count applications/adoptions for this user
    application_count = Adoption.objects.filter(email=email).count()
    
    # Placeholders for other stats until models are expanded
    return JsonResponse({
        "status": "success",
        "stats": {
            "applications": application_count,
            "favorites": 0, # Placeholder
            "badges": "Pet Lover"
        }
    })


# ---------------- VOLUNTEER ----------------
@csrf_exempt
def volunteer_register(request):
    if request.method != "POST":
        return JsonResponse({
            "status": "error",
            "message": "POST method required"
        }, status=405)

    data = json.loads(request.body)

    Volunteer.objects.create(
        first_name=data.get("first_name"),
        last_name=data.get("last_name"),
        email=data.get("email"),
        phone_number=data.get("phone_number"),
        skills=data.get("skills"),
    )

    return JsonResponse({
        "status": "success",
        "message": "Thank you for volunteering 🐾"
    })

# ---------------- DONATION ----------------
@csrf_exempt
def donation_create(request):
    if request.method != "POST":
        return JsonResponse({
            "status": "error",
            "message": "POST method required"
        }, status=405)

    try:
        data = json.loads(request.body)

        full_name = data.get("full_name")
        email = data.get("email")
        amount = data.get("amount")
        message = data.get("message")

        # 🔒 Validation
        if not all([full_name, email]):
            return JsonResponse({
                "status": "error",
                "message": "Name and Email are required"
            }, status=400)

        Donation.objects.create(
            full_name=full_name,
            email=email,
            amount=amount,
            payment_method=data.get("payment_method", "other"),
            message=message or ""
        )

        return JsonResponse({
            "status": "success",
            "message": "Thank you for supporting PetCrib 🐾"
        }, status=201)

    except json.JSONDecodeError:
        return JsonResponse({
            "status": "error",
            "message": "Invalid JSON data"
        }, status=400)

    except Exception as e:
        return JsonResponse({
            "status": "error",
            "message": str(e)
        }, status=500)
    
# ---------------- CONTACT MESSAGE ----------------
@csrf_exempt
def contact_message(request):
    if request.method != "POST":
        return JsonResponse({
            "status": "error",
            "message": "POST method required"
        }, status=405)

    try:
        data = json.loads(request.body)

        name = data.get("name")
        email = data.get("email")
        subject = data.get("subject")
        message = data.get("message")

        if not all([name, email, subject, message]):
            return JsonResponse({
                "status": "error",
                "message": "All fields are required"
            }, status=400)

        ContactMessage.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message
        )

        return JsonResponse({
            "status": "success",
            "message": "Message sent successfully 🐾"
        }, status=201)

    except json.JSONDecodeError:
        return JsonResponse({
            "status": "error",
            "message": "Invalid JSON"
        }, status=400)

    except Exception as e:
        return JsonResponse({
            "status": "error",
            "message": str(e)
        }, status=500)