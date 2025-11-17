from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.
class User(AbstractUser):
    USER_TYPES = [
        ('customer', 'Customer'),
        ('vendor', 'Vendor'),
    ]
    phone = models.CharField(max_length=50, blank=True, null=True)
    location = models.CharField(max_length=100)
    user_type = models.CharField(max_length=100, choices=USER_TYPES, default='customer')  

    def __str__(self):
        return f"{self.username}"