from django.db import models


class Crop(models.Model):
    name = models.CharField("작물명", max_length=50)
    growth_stage = models.CharField("생육 단계", max_length=50)
    status = models.CharField("상태", max_length=20)
    planted_date = models.DateField("심은 날짜")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "작물"
        verbose_name_plural = "작물"


class SensorData(models.Model):
    temperature = models.FloatField("온도")
    humidity = models.FloatField("습도")
    soil_moisture = models.FloatField("토양 수분")
    light = models.FloatField("조도")
    measured_at = models.DateTimeField("측정 시간", auto_now_add=True)

    def __str__(self):
        return f"{self.measured_at} 센서 데이터"

    class Meta:
        verbose_name = "센서 데이터"
        verbose_name_plural = "센서 데이터"


class DeviceStatus(models.Model):
    name = models.CharField("장비명", max_length=50)
    is_on = models.BooleanField("작동 여부", default=False)
    updated_at = models.DateTimeField("수정 시간", auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "장비 상태"
        verbose_name_plural = "장비 상태"