import json
from functools import cache
from pathlib import Path

import requests
from sightSeens import landmarks

from a1_start.core.models import MeteoResponse, Point

host = "https://api.open-meteo.com"
version = "v1"
mode = "forecast"
latitude: float
longitude: float


def get_meteo_url(longitude: float, latitude: float):
    return f"{host}/{version}/{mode}?current_weather=true&latitude={latitude}&longitude={longitude}"


kazan_tample = landmarks[0]
gps = kazan_tample.location


# print(" **************** ", response.json())


def fetch_weather(point: Point) -> MeteoResponse:
    url = get_meteo_url(point.longitude, point.latitude)
    response = requests.get(url)
    validated_response = MeteoResponse.model_validate(response.json())

    # print(json.dumps(jsoned_resp, indent=2))
    # print("validated_response :::", validated_response)

    return validated_response


@cache
def get_weather_descriptions() -> dict[int, str]:
    path = Path(__file__).parent / "weather_codes.json"
    with open(path, encoding="utf-8") as f:
        raw = json.load(f)
    return {item["code"]: item["description_ru"] for item in raw["weathercodes"]}


def show_weather(point: Point):
    data = fetch_weather(point)
    w_data = data.current_weather
    unit_data = data.current_weather_units
    descriptions = get_weather_descriptions()
    print(f"Температура: {w_data.temperature}{unit_data.temperature}")
    print(
        f"Ветер:{w_data.windspeed}{unit_data.windspeed} направление: {w_data.winddirection}{unit_data.winddirection}"
    )
    print(
        f"Код погоды: {w_data.weathercode} — {descriptions.get(w_data.weathercode, 'описание не найдено')}"
    )


show_weather(gps)
