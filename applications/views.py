from django.shortcuts import redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from jobs.models import Job
from .models import Application

@login_required
def apply_job(request, job_id):
    if request.user.user_type != 'seeker':
        messages.error(request, "Only job seekers can apply.")
        return redirect('job_list')

    job = get_object_or_404(Job, id=job_id)

    # Check if already applied
    if Application.objects.filter(job=job, applicant=request.user).exists():
        messages.info(request, "You have already applied for this job.")
        return redirect('job_list')

    # Create application
    Application.objects.create(
        job=job,
        applicant=request.user,
        cover_letter=request.POST.get('cover_letter', '')  # Optional later
    )
    messages.success(request, f"Applied successfully for {job.title}!")
    return redirect('job_list')