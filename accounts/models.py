from django.db import models
from django.contrib.auth.models import User
# Create your models here.
ROLE_CHOICES = (
    ('candidate','Candidate'),
    ('recruiter','Recruiter'),
)

class Profile(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )
    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES
    )
    def __str__(self):
        return self.user.username


resume = models.FileField(
    upload_to='resumes/',
    blank=True,
    null=True
)

profile_image = models.ImageField(upload_to="profile_images/", blank=True, null=True)
