from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("create-job/", views.create_job, name="create_job"),
    path("job/<int:job_id>/", views.job_detail, name="job_detail"),
    path("apply-job/<int:job_id>/", views.apply_job, name="apply_job"),
    path(
        "job-applications/<int:job_id>/",
        views.job_applications,
        name="job_applications",
    ),
    path("save-job/<int:job_id>/", views.save_job, name="save_job"),
    path("saved-jobs/", views.saved_jobs, name="saved_jobs"),
    path(
        "remove-saved-job/<int:saved_id>/",
        views.remove_saved_job,
        name="remove_saved_job",
    ),
    path("ajax-search/", views.ajax_search_jobs, name="ajax_search_jobs"),
    path("edit-job/<int:job_id>/", views.edit_job, name="edit_job"),
    path("delete-job/<int:job_id>/", views.delete_job, name="delete_job"),
]
