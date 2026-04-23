from django.db import models
from django.contrib.auth.models import AbstractUser


# Create your models here.

class CustomUserModel(AbstractUser):
    profile_image = models.ImageField(upload_to='profile_image', null=True, blank=True)