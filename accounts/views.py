from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.utils import timezone
from datetime import timedelta
import random
from .models import User, OTP

# Registration View
def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        password2 = request.POST.get("password2")
        user_type = request.POST.get("user_type", "seeker")

        if not all([username, email, password, password2]):
            messages.error(request, "All fields are required.")
            return render(request, "accounts/register.html")

        if password != password2:
            messages.error(request, "Passwords do not match.")
            return render(request, "accounts/register.html")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken.")
            return render(request, "accounts/register.html")

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered.")
            return render(request, "accounts/register.html")

        user = User.objects.create_user(username=username, email=email, password=password)
        user.user_type = user_type
        user.is_active = False
        user.save()

        code = str(random.randint(100000, 999999))
        OTP.objects.create(user=user, code=code)

        send_mail(
            'JobHub - Your OTP Code',
            f'Hello {username},\n\nYour OTP is: {code}\nValid for 5 minutes.\n\nThank you!',
            settings.DEFAULT_FROM_EMAIL,
            [email],
            fail_silently=False,
        )

        messages.success(request, "Registration successful! OTP sent.")
        return redirect('verify_otp', user_id=user.id)

    return render(request, "accounts/register.html")


# OTP Verification
def verify_otp_view(request, user_id):
    try:
        user = User.objects.get(id=user_id)
    except User.DoesNotExist:
        messages.error(request, "Invalid user.")
        return redirect('register')

    if request.method == "POST":
        otp_input = request.POST.get("otp")

        try:
            otp_entry = OTP.objects.filter(user=user).latest('created_at')
        except OTP.DoesNotExist:
            messages.error(request, "No OTP found.")
            return render(request, "accounts/verify_otp.html", {"user_id": user_id})

        if otp_entry.code == otp_input and otp_entry.created_at >= timezone.now() - timedelta(minutes=5):
            user.is_active = True
            user.save()
            otp_entry.delete()
            login(request, user)
            messages.success(request, f"Welcome, {user.username}!")

            return redirect('/job/')  # Go to jobs dashboard

        else:
            messages.error(request, "Invalid or expired OTP.")

    return render(request, "accounts/verify_otp.html", {"user_id": user_id})


# Login View
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            if user.is_active:
                login(request, user)
                messages.success(request, f"Welcome back, {user.username}!")
                return redirect('/job/')  # Go to jobs dashboard
            else:
                messages.info(request, "Please verify your email.")
                return redirect('verify_otp', user_id=user.id)
        else:
            messages.error(request, "Invalid username or password.")

    return render(request, "accounts/login.html")