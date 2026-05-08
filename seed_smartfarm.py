from smartfarm.models import Crop, SensorData, DeviceStatus
from datetime import date

Crop.objects.create(
    name="상추",
    growth_stage="생육중",
    status="정상",
    planted_date=date.today()
)

SensorData.objects.create(
    temperature=32.0,
    humidity=20.0,
    soil_moisture=55.0,
    light=900.0
)

SensorData.objects.create(
    temperature=28.5,
    humidity=45.0,
    soil_moisture=61.0,
    light=750.0
)

DeviceStatus.objects.create(
    name="환풍기",
    is_on=True
)

print("테스트 데이터 등록 완료")