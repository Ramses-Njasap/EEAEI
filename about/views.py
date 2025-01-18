from django.http import HttpResponse
from django.shortcuts import render
from django.views import View
from django.db.models import Count

from courses.models import Tutor, Course, CourseCategory
from blogs.models import Blog
from home.models import PaymentInfo


class AboutView(View):
    def get(self, request, *args, **kwargs):

        tutors = Tutor.objects.order_by('?')[:3]
        courses = Course.objects.order_by('?')[:3]
        blogs = Blog.objects.order_by('?')[:2]
        payments = PaymentInfo.objects.all()

        categories_with_course_counts = CourseCategory.objects.annotate(
            course_count=Count('course')
        )

        context = {
            "tutors": tutors,
            "courses": courses,
            "blogs": blogs,
            "course_categories": categories_with_course_counts,
            "payments": payments
        }

        # Return data rendered with a template
        return render(
            request,
            "about/about.html",
            context
        )
