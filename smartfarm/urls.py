from django.urls import path
from . import views

app_name = "smartfarm"

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("sensors/", views.sensor_list, name="sensor_list"),
    path("crops/", views.crop_list, name="crop_list"),
    path("equipment/", views.equipment_list, name="equipment_list"),
]