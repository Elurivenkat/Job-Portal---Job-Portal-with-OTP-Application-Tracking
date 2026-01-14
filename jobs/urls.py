from django.urls import path
from .views import job_list, job_detail, apply_job

urlpatterns = [
    path('', job_list, name='job_list'),               # /job/ → jobs dashboard
    path('<int:id>/', job_detail, name='job_detail'),  # /job/12/ → job detail
    path('<int:id>/apply/', apply_job, name='apply_job'),  # /job/12/apply/ → apply
]