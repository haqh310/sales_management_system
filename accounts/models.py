from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    ROLE_CHOICES = (
        ('manager', 'Manager'),
        ('sale', 'Sale'),
    )
    role = models.CharField(max_length=10, choices=ROLE_CHOICES)
    full_name = models.CharField(max_length=255, null=True, blank=True)

    def is_manager(self):
        return self.role == "manager"

    def is_sale(self):
        return self.role == "sale"

