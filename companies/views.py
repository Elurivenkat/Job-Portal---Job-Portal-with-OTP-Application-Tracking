from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from jobs.models import Job, Category  # ← Fixed: imported Category

@login_required
def company_dashboard(request):
    if request.user.user_type != 'company':
        messages.error(request, "Only companies can access this page.")
        return redirect('job_list')

    jobs = Job.objects.filter(company=request.user).order_by('-created_at')

    if request.method == 'POST':
        title = request.POST['title']
        description = request.POST['description']
        location = request.POST['location']
        salary = request.POST['salary']
        category_id = request.POST['category']

        Job.objects.create(
            title=title,
            description=description,
            location=location,
            salary=salary,
            category_id=category_id,
            company=request.user
        )
        messages.success(request, "Job posted successfully!")
        return redirect('company_dashboard')

    categories = Category.objects.all()
    context = {
        'jobs': jobs,
        'categories': categories,
    }
    return render(request, 'companies/dashboard.html', context)