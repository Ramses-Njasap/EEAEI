from django.urls import path
from teds.views import TedsView

app_name="teds"
urlpatterns = [
    path(
        "",
        TedsView.as_view(),
        name="teds"
    )
]
