from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Profile
from jobs.models import Job, Application

# Register View
def register_view(request):

    if request.method == "POST":

        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        role = request.POST.get("role")

        # Check username
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect("register")

        # Create User
        user = User.objects.create_user(
            username=username, email=email, password=password
        )

        # Create Profile
        Profile.objects.create(user=user, role=role)

        messages.success(request, "Account created successfully")
        return redirect("login")

    return render(request, "accounts/register.html")


# Login View
def login_view(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:

            login(request, user)

            profile = user.profile

            if profile.role == "recruiter":
                return redirect("recruiter_dashboard")

            else:
                return redirect("candidate_dashboard")

        else:
            messages.error(request, "Invalid username or password")

    return render(request, "accounts/login.html")


# Logout View
def logout_view(request):

    logout(request)
    return redirect("login")


@login_required
def recruiter_dashboard(request):

    jobs = Job.objects.filter(recruiter=request.user)

    total_jobs = jobs.count()

    total_applications = Application.objects.filter(job__recruiter=request.user).count()

    context = {
        "jobs": jobs,
        "total_jobs": total_jobs,
        "total_applications": total_applications,
    }

    return render(request, "accounts/recruiter_dashboard.html", context)


@login_required
def candidate_dashboard(request):

    applied_jobs = Application.objects.filter(applicant=request.user)

    context = {"applied_jobs": applied_jobs}

    return render(request, "accounts/candidate_dashboard.html", context)


@login_required
def upload_resume(request):

    profile = request.user.profile

    if request.method == "POST":

        resume = request.FILES.get("resume")

        profile.resume = resume

        profile.save()

        messages.success(request, "Resume uploaded successfully")

        return redirect("candidate_dashboard")

    return render(request, "accounts/upload_resume.html")


@login_required
def upload_profile_image(request):

    profile = request.user.profile

    if request.method == "POST":

        image = request.FILES.get("profile_image")

        profile.profile_image = image

        profile.save()

        messages.success(request, "Profile image uploaded successfully")

        return redirect("candidate_dashboard")

    return render(request, "accounts/upload_profile_image.html")
