from django.contrib import admin
from django.contrib.auth.models import Group, User
from django.contrib.auth.admin import UserAdmin as DefaultUserAdmin
from django.contrib.admin.sites import NotRegistered
from .models import Crop, SensorData, Equipment


@admin.register(Crop)
class CropAdmin(admin.ModelAdmin):
    actions = None
    list_display = ("id", "name", "growth_stage", "status", "planted_at")
    fields = ("name", "variety", "location", "growth_stage", "status", "planted_at")


@admin.register(SensorData)
class SensorDataAdmin(admin.ModelAdmin):
    actions = None
    list_display = ("id", "temperature", "humidity", "soil_moisture", "light", "measured_at")
    fields = ("temperature", "humidity", "soil_moisture", "light", "measured_at")


@admin.register(Equipment)
class EquipmentAdmin(admin.ModelAdmin):
    actions = None
    list_display = ("id", "name", "equipment_type", "location", "status", "checked_at")
    fields = ("name", "equipment_type", "location", "status")


try:
    admin.site.unregister(Group)
except NotRegistered:
    pass


admin.site.unregister(User)

@admin.register(User)
class CustomUserAdmin(DefaultUserAdmin):
    list_filter = ()