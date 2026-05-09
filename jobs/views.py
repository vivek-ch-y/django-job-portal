from .models import Job, Application, SavedJob
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Job, Application
from .forms import JobForm
from django.http import JsonResponse

def home(request):

    jobs = Job.objects.all().order_by("-created_at")

    search_query = request.GET.get("search")

    location_query = request.GET.get("location")

    # Search by title
    if search_query:

        jobs = jobs.filter(title__icontains=search_query)

    # Search by location
    if location_query:

        jobs = jobs.filter(location__icontains=location_query)

    context = {"jobs": jobs}

    return render(request, "home.html", context)


# Create Job
@login_required
def create_job(request):

    if request.user.profile.role != "recruiter":

        messages.error(request, "Only recruiters can post jobs")

        return redirect("home")

    if request.method == "POST":

        form = JobForm(request.POST, request.FILES)

        if form.is_valid():

            job = form.save(commit=False)

            job.recruiter = request.user

            job.save()

            return redirect("home")

    else:

        form = JobForm()

    context = {"form": form}

    return render(request, "jobs/create_job.html", context)


# Job Detail
def job_detail(request, job_id):

    job = get_object_or_404(Job, id=job_id)

    context = {"job": job}

    return render(request, "jobs/job_detail.html", context)


# Apply Job
@login_required
def apply_job(request, job_id):

    if request.user.profile.role != "candidate":

        messages.error(request, "Only candidates can apply for jobs")

        return redirect("home")

    job = get_object_or_404(Job, id=job_id)

    already_applied = Application.objects.filter(
        job=job, applicant=request.user
    ).exists()

    if already_applied:

        messages.warning(request, "You already applied for this job")

        return redirect("job_detail", job_id=job.id)

    Application.objects.create(job=job, applicant=request.user)

    messages.success(request, "Application submitted successfully")

    return redirect("job_detail", job_id=job.id)


@login_required
def job_applications(request, job_id):

    job = get_object_or_404(Job, id=job_id, recruiter=request.user)

    applications = Application.objects.filter(job=job)

    context = {"job": job, "applications": applications}

    return render(request, "jobs/job_applications.html", context)


@login_required
def save_job(request, job_id):

    if request.user.profile.role != "candidate":

        messages.error(request, "Only candidates can save jobs")

        return redirect("home")

    job = get_object_or_404(Job, id=job_id)

    already_saved = SavedJob.objects.filter(user=request.user, job=job).exists()

    if already_saved:

        messages.warning(request, "Job already saved")

    else:

        SavedJob.objects.create(user=request.user, job=job)

        messages.success(request, "Job saved successfully")

    return redirect("job_detail", job_id=job.id)


@login_required
def saved_jobs(request):

    saved_jobs = SavedJob.objects.filter(user=request.user)

    context = {"saved_jobs": saved_jobs}

    return render(request, "jobs/saved_jobs.html", context)


@login_required
def remove_saved_job(request, saved_id):

    saved_job = get_object_or_404(SavedJob, id=saved_id, user=request.user)

    saved_job.delete()

    messages.success(request, "Saved job removed")

    return redirect("saved_jobs")


def ajax_search_jobs(request):

    query = request.GET.get("query", "")

    jobs = Job.objects.filter(title__icontains=query)

    data = []

    for job in jobs:

        data.append(
            {
                "id": job.id,
                "title": job.title,
                "company": job.company_name,
                "location": job.location,
                "salary": job.salary,
            }
        )

    return JsonResponse({"jobs": data})


@login_required
def edit_job(request, job_id):

    job = get_object_or_404(Job, id=job_id, recruiter=request.user)

    if request.method == "POST":

        form = JobForm(request.POST, request.FILES, instance=job)

        if form.is_valid():

            form.save()

            messages.success(request, "Job updated successfully")

            return redirect("recruiter_dashboard")

    else:

        form = JobForm(instance=job)

    context = {"form": form}

    return render(request, "jobs/edit_job.html", context)


@login_required
def delete_job(request, job_id):

    job = get_object_or_404(Job, id=job_id, recruiter=request.user)

    job.delete()

    messages.success(request, "Job deleted successfully")

    return redirect("recruiter_dashboard")


