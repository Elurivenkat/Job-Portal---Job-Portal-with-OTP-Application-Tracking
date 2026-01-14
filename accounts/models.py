from django.contrib.auth.models import AbstractUser
from django.db import models
import random
from datetime import timedelta
from django.utils import timezone

class User(AbstractUser):
    USER_TYPE_CHOICES = (
        ('seeker', 'Job Seeker'),
        ('company', 'Company/HR'),
    )
    user_type = models.CharField(max_length=10, choices=USER_TYPE_CHOICES, default='seeker')
    email_verified = models.BooleanField(default=False)

    def __str__(self):
        return self.username


class OTP(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    code = models.CharField(max_length=6)
    created_at = models.DateTimeField(auto_now_add=True)

    @staticmethod
    def generate_otp():
        return str(random.randint(100000, 999999))

    def is_expired(self):
        return timezone.now() > self.created_at + timedelta(minutes=5)

    def __str__(self):
        return f"{self.user.username} - {self.code}"