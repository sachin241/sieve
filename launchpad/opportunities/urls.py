from django.urls import path

from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("add/", views.add_opportunity, name="add_opportunity"),
    path("opportunity/<int:pk>/", views.opportunity_detail, name="opportunity_detail"),
]
