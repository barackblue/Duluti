from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import update_session_auth_hash
from .models import *

@login_required
def my_profile(request):
    return redirect('profile', username=request.user.username)

@login_required
def profile_view(request, username):
    user_obj = get_object_or_404(User, username=username)
    profile, created = Profile.objects.get_or_create(user=user_obj)

    is_owner = request.user == user_obj

    if request.method == "POST" and is_owner:

        # Update bio
        profile.bio = request.POST.get("bio", profile.bio)

        # Update avatar (delete old first)
        if request.FILES.get("avatar"):
            if profile.avatar:
                profile.avatar.delete()
            profile.avatar = request.FILES["avatar"]

        # Update social links
        
        profile.github = request.POST.get("github", profile.github)
        profile.twitter = request.POST.get("twitter", profile.twitter)
        profile.linkedin = request.POST.get("linkedin", profile.linkedin)
        profile.instagram = request.POST.get("instagram", profile.instagram)

        profile.save()
        # Update email
        new_email = request.POST.get("email")

        if new_email and new_email != user_obj.email:
            # Optional: prevent duplicate emails
            if not User.objects.filter(email=new_email).exclude(pk=user_obj.pk).exists():
                user_obj.email = new_email
                user_obj.save()
                messages.success(request, "Email updated successfully.")
            else:
                messages.error(request, "This email is already in use.")

        # Change password
        current_pass = request.POST.get("current_password")
        new_pass = request.POST.get("new_password")

        if current_pass and new_pass:
            if request.user.check_password(current_pass):
                request.user.set_password(new_pass)
                request.user.save()
                update_session_auth_hash(request, request.user)
                messages.success(request, "Password updated successfully.")
            else:
                messages.error(request, "Current password incorrect.")

        return redirect("profile", username=user_obj.username)

    context = {
        "profile_user": user_obj,
        "profile": profile,
        "is_owner": is_owner
    }

    return render(request, "accounts/profile.html", context)

def land_view(request):
    return render(request, 'accounts/land.html')



def custom_404_view(request, exception):
    return render(request, "accounts/404.html", status=404)