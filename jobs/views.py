from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Job
from resumes.models import Resume
from applications.models import Application

@login_required
def job_list(request):
    jobs = Job.objects.all().order_by('-created_at')
    return render(request, 'jobs/job_list.html', {'jobs': jobs})

@login_required
def job_detail(request, id):
    job = get_object_or_404(Job, id=id)
    return render(request, 'jobs/job_detail.html', {'job': job})

@login_required
def apply_job(request, id):
    job = get_object_or_404(Job, id=id)

    if request.user.user_type != 'seeker':
        messages.error(request, "Only job seekers can apply.")
        return redirect('job_list')

    resume = Resume.objects.filter(user=request.user).first()
    if not resume:
        messages.error(request, "Please upload your resume first.")
        return redirect('upload_resume')

    application, created = Application.objects.get_or_create(
        job=job,
        applicant=request.user,
        defaults={'resume': resume}
    )

    if created:
        messages.success(request, "Applied successfully!")
    else:
        messages.info(request, "You have already applied.")

    return redirect('job_list')