from django.shortcuts import render, redirect
from .models import Crop, SensorData, Equipment


def dashboard(request):
    crop_count = Crop.objects.count()
    sensor_count = SensorData.objects.count()
    equipment_count = Equipment.objects.count()

    normal_equipment_count = Equipment.objects.filter(status="normal").count()
    warning_equipment_count = Equipment.objects.filter(status="warning").count()
    broken_equipment_count = Equipment.objects.filter(status="broken").count()

    latest_sensor = SensorData.objects.order_by("-id").first()

    # 그래프에 사용할 최근 센서 데이터
    chart_sensors = list(SensorData.objects.order_by("id")[:10])

    sensor_labels = [str(sensor.id) for sensor in chart_sensors]
    temperature_values = [sensor.temperature for sensor in chart_sensors]
    humidity_values = [sensor.humidity for sensor in chart_sensors]
    light_values = [sensor.light for sensor in chart_sensors]

    context = {
        "crop_count": crop_count,
        "sensor_count": sensor_count,
        "equipment_count": equipment_count,
        "normal_equipment_count": normal_equipment_count,
        "warning_equipment_count": warning_equipment_count,
        "broken_equipment_count": broken_equipment_count,
        "latest_sensor": latest_sensor,

        # 그래프용 데이터
        "sensor_labels": sensor_labels,
        "temperature_values": temperature_values,
        "humidity_values": humidity_values,
        "light_values": light_values,
    }

    return render(request, "dashboard.html", context)


def crops(request):
    crops = Crop.objects.all().order_by("-id")

    context = {
        "crops": crops,
    }

    return render(request, "crops.html", context)


def sensors(request):
    if request.method == "POST":
        SensorData.objects.create(
            temperature=request.POST.get("temperature") or None,
            humidity=request.POST.get("humidity") or None,
            soil_moisture=request.POST.get("soil_moisture") or None,
            light=request.POST.get("light") or None,
        )
        return redirect("sensors")

    sensor_data_list = SensorData.objects.all().order_by("-id")

    context = {
        "sensor_data_list": sensor_data_list,
        "sensors": sensor_data_list,
    }

    return render(request, "sensors.html", context)


def equipment(request):
    devices = Equipment.objects.all().order_by("-id")

    context = {
        "devices": devices,
    }

    return render(request, "equipment.html", context)


sensor_data = sensors
index = dashboard