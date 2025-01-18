from django.contrib import admin

from .models import Ted, TedCategory, TedCategoryTopic

# Register your models here.

admin.site.register(Ted)
admin.site.register(TedCategory)
admin.site.register(TedCategoryTopic)
