from core.models import CityLandmark, Point
from pydantic_core import ValidationError

landmarks = [
    CityLandmark(
        name="Казанский Собор",
        category="собор",
        location=Point(latitude=59.934214, longitude=30.323885),
        rating=5,
    ),
    CityLandmark(
        name="Домик Петра I",
        category="музей",
        location=Point(latitude=59.953317, longitude=30.330842),
        rating=4.9,
    ),
    CityLandmark(
        name="Московский вокзал",
        category="вокзал",
        location=Point(latitude=59.930018, longitude=30.362126),
        rating=4.9,
    ),
]

for lm in landmarks:
    print(f"{lm.name} {lm.category} - рейтинг: {lm.rating}")

# ------ Проверка Валидации ------
#

try:
    bad = CityLandmark(
        name="Test",
        category="test",
        location=Point(latitude=59.93, longitude=30.32),
        rating=3,
    )
except ValidationError as e:
    print(f"Ошибка рейтинга: {e}")

try:
    bad = CityLandmark(
        name="Test",
        category="test",
        location=Point(latitude=59.93, longitude=30.32),
        rating=4,
        # rating="seven",
    )
except ValidationError as e:
    print(f"Ошибка рейтинга: {e} - строка")
