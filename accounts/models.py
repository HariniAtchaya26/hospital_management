from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = [
        ("Admin", "Admin"),
        ("Doctor", "Doctor"),
        ("Nurse", "Nurse"),
        ("Patient", "Patient"),
    ]
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="Patient")

    def __str__(self):
        return self.username
