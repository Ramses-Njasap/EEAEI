from django.urls import path
from courses.views import CoursesView, CourseDetailView

app_name="courses"
urlpatterns = [
    path(
        "",
        CoursesView.as_view(),
        name="courses"
    ),
    path(
        "course/<int:pk>/",
        CourseDetailView.as_view(),
        name="details"
    )
]