from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('candidate/', views.candidate_dashboard, name='candidate_dashboard'),
    path('candidate/upload_resume/', views.resume_upload, name='resume_upload'),
    path('employer/', views.employer_dashboard, name='employer_dashboard'),
    path('employer/post/', views.job_post, name='job_post'),
    path('job/<int:job_id>/apply/', views.apply_job, name='apply_job'),
]
