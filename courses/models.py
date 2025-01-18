from django.db import models
import cloudinary.models
from tinymce.models import HTMLField


class Tutor(models.Model):
    name = models.CharField(max_length=255, help_text="Tutor's full name")
    image_url = cloudinary.models.CloudinaryField('image', help_text="URL of the tutor's image")
    expertise = models.CharField(max_length=255, help_text="Tutor's area of expertise")
    facebook_url = models.URLField(max_length=500, blank=True, help_text="Tutor's Facebook profile URL")
    instagram_url = models.URLField(max_length=500, blank=True, help_text="Tutor's Instagram profile URL")
    linkedin_url = models.URLField(max_length=500, blank=True, help_text="Tutor's LinkedIn profile URL")
    twitter_url = models.URLField(max_length=500, blank=True, help_text="Tutor's Twitter profile URL")

    def __str__(self):
        return f"{self.name} - Expertise: {self.expertise}"


class CourseCategory(models.Model):
    name = models.CharField(max_length=150)
    svg = cloudinary.models.CloudinaryField('image', null=True, blank=True, help_text="URL for the course cover svg")

class Course(models.Model):
    tutor = models.ForeignKey(Tutor, on_delete=models.CASCADE, related_name="courses", help_text="Tutor teaching this course")
    title = models.CharField(
        max_length=100, default="Default Title For Course"
    )
    category = models.ForeignKey(CourseCategory, on_delete=models.CASCADE)
    video_url = models.URLField(max_length=500, blank=True, null=True, help_text="URL of the Course video (optional)")
    image_url = cloudinary.models.CloudinaryField('image', help_text="URL for the course cover image")
    description = HTMLField(help_text="Detailed description of the course")
    short_description = models.CharField(max_length=255, help_text="Short summary of the course")
    upload_date = models.DateTimeField(auto_now_add=True, help_text="Date and time when the course was uploaded")
    start_date = models.DateField(help_text="Start date of the course")

    def __str__(self):
        return f"{self.short_description} by {self.tutor.name}"
