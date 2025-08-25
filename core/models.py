from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from django.db import models
from uuid import uuid4




class BaseUser(AbstractBaseUser, PermissionsMixin):

    
    id = models.UUIDField(primary_key=True, default=uuid4, unique=True, editable=False)
    email = models.EmailField(max_length=255, unique=True)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    date_joined = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    password = models.CharField(max_length=255)
    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    def __str__(self):
        return str(self.id)
    

