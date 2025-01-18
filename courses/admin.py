from django.contrib import admin
from .models import Tutor, CourseCategory, Course

from tinymce.widgets import TinyMCE
from django.db import models

# Tutor Admin
@admin.register(Tutor)
class TutorAdmin(admin.ModelAdmin):
    list_display = ("name", "expertise", "facebook_url", "instagram_url", "linkedin_url", "twitter_url")
    search_fields = ("name", "expertise")
    list_filter = ("expertise",)
    ordering = ("name",)
    fieldsets = (
        (None, {
            "fields": ("name", "image_url", "expertise")
        }),
        ("Social Media Links", {
            "fields": ("facebook_url", "instagram_url", "linkedin_url", "twitter_url"),
            "classes": ("collapse",),
        }),
    )

# CourseCategory Admin
@admin.register(CourseCategory)
class CourseCategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "svg")
    search_fields = ("name",)

# Course Admin
@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("short_description", "category", "tutor", "start_date", "upload_date")
    list_filter = ("category", "tutor", "start_date")
    search_fields = ("short_description", "description", "tutor__name", "category__name")
    ordering = ("-upload_date",)
    exclude = ('upload_date',)  # Exclude the upload_date field from the form

    formfield_overrides = {
        models.TextField: {'widget': TinyMCE()},
    }

    fieldsets = (
        (None, {
            "fields": ("tutor", "category", "short_description", "description")
        }),
        ("Media", {
            "fields": ("image_url", "video_url"),
        }),
        ("Dates", {
            "fields": ("start_date",),
        }),
    )

