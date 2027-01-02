from django.urls import path
from . import views


urlpatterns = [
    path("", views.index, name="index"),
    path(
        "bouquets/<int:bouquet_id>/",
        views.bouquet_detail,
        name="bouquet_detail",
    ),
]