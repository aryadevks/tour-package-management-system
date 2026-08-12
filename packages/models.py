from django.db import models

# Create your models here.
from django.db import models


class Package(models.Model):
    package_name=models.CharField(max_length=100)
    destination=models.CharField(max_length=100)
    duration=models.CharField(max_length=100)
    price=models.CharField(max_length=100)