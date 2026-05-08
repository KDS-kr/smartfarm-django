from django.contrib import admin
from django.urls import path
from departments import views


urlpatterns = [
    path("admin/", admin.site.urls),

    path("", views.dashboard, name="dashboard"),
    path("crops/", views.crops, name="crops"),
    path("sensors/", views.sensors, name="sensors"),


    path("sensor-data/", views.sensors, name="sensor_data"),

    path("equipment/", views.equipment, name="equipment"),
]