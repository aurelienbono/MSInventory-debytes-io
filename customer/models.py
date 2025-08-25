from django.db import models
from core.models import BaseUser

class Customers(BaseUser):

    full_name = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return f"{self.id}"
