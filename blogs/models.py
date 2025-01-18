from django.db import models
from django.utils.timezone import now
import cloudinary.models
from tinymce.models import HTMLField


class Blog(models.Model):
    title = models.CharField(max_length=255, help_text="Title of the blog")
    category = models.CharField(max_length=100, default="English", help_text="Category of the blog")
    image_url = cloudinary.models.CloudinaryField('image', help_text="URL for the course cover image")
    short = models.CharField(max_length=200, null=True)
    content = HTMLField(help_text="Content of the blog")
    created_at = models.DateTimeField(default=now, help_text="Timestamp when the blog was created")

    def __str__(self):
        return self.title
