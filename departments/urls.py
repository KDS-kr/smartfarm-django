from django.urls import path
from . import views
from .views import SensorDataUpdateView

urlpatterns = [
    path("sensors/", views.sensors, name="sensors"),
    path("sensors/<int:pk>/edit/", views.sensor_update, name="sensor_update"),
]
