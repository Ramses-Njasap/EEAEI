from django.http import HttpResponse
from django.shortcuts import render
from django.views import View
from django.db.models import Q

from .models import Course

class CoursesView(View):
    def get(self, request, *args, **kwargs):

        query = request.GET.get('query', None)  # Get the search query from the GET request

        if query:
            # Perform the search using Q objects and icontains for case-insensitive search
            courses = Course.objects.filter(
                Q(short_description__icontains=query) |
                Q(description__icontains=query) |
                Q(tutor__name__icontains=query) |  # Searching across related Tutor name
                Q(category__name__icontains=query)  # Searching across related CourseCategory name
            )
        else:

            courses = Course.objects.all().order_by('-pk')

        context = {
            "courses": courses
        }

        # Return data rendered with a template
        return render(
            request,
            "courses/courses.html",
            context
        )


class CourseDetailView(View):
    def get(self, request, pk, *args, **kwargs):

        course = Course.objects.get(pk=pk)

        context = {
            "course": course
        }

        # Return data rendered with a template
        return render(
            request,
            "courses/details.html",
            context
        )
