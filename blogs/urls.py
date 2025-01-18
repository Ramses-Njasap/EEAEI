from django.urls import path
from blogs.views import BlogsView, BlogDetailView

app_name="blogs"
urlpatterns = [
    path(
        "",
        BlogsView.as_view(),
        name="blogs"
    ),
    path(
        "course/<int:pk>/",
        BlogDetailView.as_view(),
        name="details"
    )
]