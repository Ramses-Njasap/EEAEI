import cloudinary.models
from django.db import models

# Create your models here.

class PaymentInfo(models.Model):
    image = cloudinary.models.CloudinaryField('image', null=True, blank=True, help_text="URL for the course cover svg")
    identifier = models.CharField(
        max_length=100
    )
    account_number = models.CharField(
        max_length=255
    )