from django.db import models
from django.contrib.auth.models import User


class Job(models.Model):

    recruiter = models.ForeignKey(User, on_delete=models.CASCADE)

    title = models.CharField(max_length=200)

    company_name = models.CharField(max_length=200)

    company_logo = models.ImageField(upload_to="company_logos/", blank=True, null=True)

    location = models.CharField(max_length=200)

    salary = models.CharField(max_length=200)

    description = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):

        return self.title


class Application(models.Model):

    job = models.ForeignKey(Job, on_delete=models.CASCADE)

    applicant = models.ForeignKey(User, on_delete=models.CASCADE)

    applied_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):

        return f"{self.applicant.username} applied for {self.job.title}"


class SavedJob(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    job = models.ForeignKey(Job, on_delete=models.CASCADE)

    saved_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):

        return f"{self.user.username} saved {self.job.title}"
