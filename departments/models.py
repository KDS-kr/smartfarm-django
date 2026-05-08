from django.db import models
from django.utils import timezone


class Crop(models.Model):
    GROWTH_STAGE_CHOICES = [
        ("seeding", "파종기"),
        ("sprouting", "발아기"),
        ("growing", "생장기"),
        ("flowering", "개화기"),
        ("fruiting", "결실기"),
        ("harvest", "수확기"),
    ]

    STATUS_CHOICES = [
        ("growing", "재배중"),
        ("harvested", "수확완료"),
        ("problem", "이상발생"),
    ]

    name = models.CharField(max_length=50, verbose_name="작물명")
    variety = models.CharField(max_length=50, verbose_name="품종", blank=True)
    location = models.CharField(max_length=100, verbose_name="재배 위치", blank=True)

    growth_stage = models.CharField(
        max_length=20,
        choices=GROWTH_STAGE_CHOICES,
        default="growing",
        verbose_name="생육 단계",
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="growing",
        verbose_name="재배 상태",
    )

    planted_at = models.DateField(default=timezone.localdate, verbose_name="심은 날짜")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="등록일")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "작물"
        verbose_name_plural = "개의 작물"


class SensorData(models.Model):
    temperature = models.FloatField(verbose_name="온도")
    humidity = models.FloatField(verbose_name="습도")
    light = models.FloatField(verbose_name="조도")
    soil_moisture = models.FloatField(null=True, blank=True, verbose_name="토양 수분")
    measured_at = models.DateTimeField(default=timezone.now, verbose_name="측정 시간")

    def __str__(self):
        return f"온도 {self.temperature}℃ / 습도 {self.humidity}%"

    class Meta:
        verbose_name = "개별 센서 데이터"
        verbose_name_plural = "개의 센서 데이터"


class Equipment(models.Model):
    STATUS_CHOICES = [
        ("normal", "정상"),
        ("warning", "점검 필요"),
        ("broken", "고장"),
    ]

    name = models.CharField(max_length=50, verbose_name="장비명")
    equipment_type = models.CharField(max_length=50, verbose_name="장비 종류")
    location = models.CharField(max_length=100, verbose_name="설치 위치")

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="normal",
        verbose_name="작동 상태",
    )

    checked_at = models.DateTimeField(auto_now=True, verbose_name="최근 점검일")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "개의 장비 상태"
        verbose_name_plural = "개의 장비 상태"