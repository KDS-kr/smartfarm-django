from django.shortcuts import render
from .models import Crop, SensorData, DeviceStatus


def dashboard(request):
    crops = Crop.objects.all()
    sensors = SensorData.objects.order_by("-measured_at")
    devices = DeviceStatus.objects.all()

    context = {
        "crop_count": crops.count(),
        "sensor_count": sensors.count(),
        "device_count": devices.count(),
        "normal_device_count": devices.filter(is_on=True).count(),
        "latest_sensor": sensors.first(),
        "devices": devices,
    }

    return render(request, "smartfarm/dashboard.html", context)


def sensor_list(request):
    sensors = SensorData.objects.order_by("-measured_at")
    return render(request, "smartfarm/sensor_list.html", {
        "sensors": sensors
    })


def crop_list(request):
    crops = Crop.objects.all()
    return render(request, "smartfarm/crop_list.html", {
        "crops": crops
    })


def equipment_list(request):
    devices = DeviceStatus.objects.all()
    return render(request, "smartfarm/equipment_list.html", {
        "devices": devices
    })