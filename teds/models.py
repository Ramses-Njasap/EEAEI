from django.db import models
from django.utils.timezone import now
import cloudinary.models

from django.core.exceptions import ValidationError
import re

def validate_duration(value):
    # Accepts hh:mm:ss or mm:ss
    if not re.match(r'^(\d{1,2}:\d{2}:\d{2}|\d{1,2}:\d{2})$', value):
        raise ValidationError(
            "Duration must be in the format hh:mm:ss or mm:ss (e.g., 01:23:45 or 12:34)."
        )

# Create your models here.

class TedCategoryTopic(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.name}"


class TedCategory(models.Model):
    name = models.CharField(max_length=100)
    topics = models.ManyToManyField(
        TedCategoryTopic,
        blank=True
    )

    def __str__(self):
        if self.topics.count() <= 0:
            return f"{self.name} | NO TOPIC"
        elif self.topics.count() == 1:
            return f"{self.name} | {self.topics.count()} topic"
        else:
            return f"{self.name} | {self.topics.count()} topics"


class Ted(models.Model):
    title = models.CharField(max_length=150)
    category = models.ForeignKey(
        TedCategory, on_delete=models.CASCADE,
        null=False, blank=False
    )
    topics = models.ForeignKey(
        TedCategoryTopic, on_delete=models.CASCADE,
        null=False, blank=False
    )
    video_url = models.URLField(
        max_length=500, 
        blank=True, 
        null=True, 
        help_text="URL of the Ted video (optional)"
    )
    image_url = cloudinary.models.CloudinaryField('image', help_text="URL for the course cover image")
    duration = models.CharField(
        max_length=20, 
        default="18:43", 
        validators=[validate_duration],
        help_text="Duration of the TedTalk (e.g., hh:mm:ss or mm:ss)"
    )
    description = models.TextField(help_text="Detailed description of the TedsTalk")
    short_description = models.CharField(max_length=255, help_text="Short summary of the TedsTalk")
    upload_date = models.DateTimeField(default=now, help_text="Date and time when the TedsTalk was uploaded")

    def __str__(self):
        return f"{self.title}"