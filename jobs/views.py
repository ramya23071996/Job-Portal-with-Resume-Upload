from django.shortcuts import render, redirect
from .models import Job, Candidate, Employer, Application
from .forms import JobForm, ResumeUploadForm, ApplicationForm
from django.contrib.auth.decorators import login_required

def home(request):
    return render(request, "jobs/home.html")

# Candidate dashboard with job list
def candidate_dashboard(request):
    jobs = Job.objects.all()
    return render(request, 'jobs/candidate_dashboard.html', {'jobs': jobs})

# Resume upload for candidates
@login_required
def resume_upload(request):
    # Try to get the Candidate, or create if missing
    candidate, created = Candidate.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        form = ResumeUploadForm(request.POST, request.FILES, instance=candidate)
        if form.is_valid():
            form.save()
            return redirect('candidate_dashboard')
    else:
        form = ResumeUploadForm(instance=candidate)
    return render(request, 'jobs/resume_upload.html', {'form': form})

# Employer dashboard to post jobs
@login_required
def employer_dashboard(request):
    jobs = Job.objects.filter(employer__user=request.user)
    return render(request, 'jobs/employer_dashboard.html', {'jobs': jobs})

@login_required
def job_post(request):
    employer, created = Employer.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        form = JobForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.employer = employer
            job.save()
            return redirect('employer_dashboard')
    else:
        form = JobForm()
    return render(request, 'jobs/job_post.html', {'form': form})

# Application submission
@login_required
def apply_job(request, job_id):
    job = Job.objects.get(pk=job_id)
    candidate = Candidate.objects.get(user=request.user)
    if request.method == 'POST':
        form = ApplicationForm(request.POST, request.FILES)
        if form.is_valid():
            app = form.save(commit=False)
            app.job = job
            app.candidate = candidate
            app.save()
            return redirect('candidate_dashboard')
    else:
        form = ApplicationForm()
    return render(request, 'jobs/apply_job.html', {'form': form, 'job': job})
