from django.urls import path
from . import views

urlpatterns = [
    path("register/", views.register_view, name="register"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("recruiter-dashboard/", views.recruiter_dashboard, name="recruiter_dashboard"),
    path("candidate-dashboard/", views.candidate_dashboard, name="candidate_dashboard"),
    path("upload-resume/", views.upload_resume, name="upload_resume"),
    path(
        "upload-profile-image/", views.upload_profile_image, name="upload_profile_image"
    ),
]
