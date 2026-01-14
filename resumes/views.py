from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Resume

@login_required
def upload_resume(request):
    if request.user.user_type != 'seeker':
        messages.error(request, "Only job seekers can upload resumes.")
        return redirect('/')

    if request.method == 'POST':
        if 'resume' in request.FILES:
            resume_file = request.FILES['resume']
            if resume_file.name.lower().endswith('.pdf'):
                Resume.objects.update_or_create(
                    user=request.user,
                    defaults={'file': resume_file}
                )
                messages.success(request, "Resume uploaded successfully! You can now apply for jobs.")
                return redirect('/')
            else:
                messages.error(request, "Only PDF files are allowed.")
        else:
            messages.error(request, "No file selected.")

    try:
        resume = Resume.objects.get(user=request.user)
    except Resume.DoesNotExist:
        resume = None

    return render(request, 'resumes/upload.html', {'resume': resume})