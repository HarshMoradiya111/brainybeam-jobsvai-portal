from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Single user table for candidates, employers and admins."""

    class Role(models.TextChoices):
        CANDIDATE = "candidate", "Candidate"
        EMPLOYER = "employer", "Employer"
        ADMIN = "admin", "Admin"

    email = models.EmailField(unique=True)
    role = models.CharField(max_length=20, choices=Role.choices, default=Role.CANDIDATE)
    phone = models.CharField(max_length=20, blank=True)

    class Meta:
        db_table = "users"

    def __str__(self):
        return self.get_full_name() or self.username
