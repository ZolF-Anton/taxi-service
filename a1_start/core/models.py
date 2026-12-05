from typing import Any, Literal

from pydantic import BaseModel, Field


class Point(BaseModel):
    "Модель точки на карте"

    longitude: float = Field(..., description="Долгота")
    latitude: float = Field(..., description="Широта")


class Geometry(BaseModel):
    "Геометрия маршрута"

    type: str = Field(..., description="Тип геометрии, exp: LineString")
    coordinates: list[list[float]] = Field(
        ..., description="Список координат маршрута [долгота, широта]"
    )


class Leg(BaseModel):
    steps: list[Any] = Field(..., description="Пошаговые указания")
    weight: float = Field(..., description='Внутренняя "ценностьт" ')
    summary: str = Field(..., description="Краткое описание")
    duration: float = Field(..., description="Время прохождения участка")
    distance: float = Field(..., description="Длина участка, м")


class Route(BaseModel):
    "Основной маршрут"

    legs: list[Leg]
    weight_name: str
    geometry: Geometry
    weight: float
    duration: float
    distance: float


class Waypoint(BaseModel):
    "Ключевая точка мршрута"

    hint: str
    location: tuple[float, float]
    name: str
    distance: float


class OSRMResponse(BaseModel):
    "Корневая модель ответа от OSRM"

    code: str
    routes: list[Route]
    waypoints: list[Waypoint]


class CityLandmark(BaseModel):
    "Достопримечательность города"

    name: str = Field(..., description="Название достопримечательности")
    category: str = Field(..., description="Категория: музей, собор, вокзал и т.д.")
    location: Point = Field(..., description="Координаты достопримечательности")
    rating: float = Field(
        ...,
        description="Рейтинг, максимум 5",
        ge=1.0,
        le=5.0,
    )

    # ----- weather ----
    #


class CurrentWeatherUnits(BaseModel):
    "Единицы измерения полей текущей погоды"

    time: str = Field(..., description="Формат времени")
    interval: Literal["seconds"] = Field(..., description="Единицы интервала")
    temperature: Literal["°C", "°F"] = Field(..., description="Единицы температуры")
    windspeed: Literal["km/h", "mph", "m/s"] = Field(
        ..., description="Единицы скорости ветра"
    )
    winddirection: Literal["°"] = Field(..., description="Единицы направления ветра")
    is_day: str = Field(..., description="Единицы признака дня")
    weathercode: Literal["wmo code"] = Field(..., description="Единицы кода погоды")


class CurrentWeather(BaseModel):
    "Текущая погода"

    time: str = Field(..., description="Время снимка в iso8601")
    interval: int = Field(..., description="Интервал обновления, сек")
    temperature: float = Field(..., description="Температура, °C")
    windspeed: float = Field(..., description="Скорость ветра, km/h")
    winddirection: float = Field(..., description="Направление ветра, °")
    is_day: int = Field(..., description="День/ночь: 1 — день, 0 — ночь")
    weathercode: int = Field(..., description="Код погоды по шкале WMO")


class MeteoResponse(BaseModel):
    "Корневая модель ответа Open-Meteo"

    longitude: float = Field(..., description="Долгота")
    latitude: float = Field(..., description="Широта")
    generationtime_ms: float = Field(..., description="Время генерации данных")
    utc_offset_seconds: float = Field(..., description="UTC OFFSET")
    timezone: str = Field(..., description="Временная зона")
    timezone_abbreviation: str = Field(..., description="Временная зона")
    elevation: float = Field(..., description="Высота над уровнем моря, м")
    current_weather_units: CurrentWeatherUnits = Field(
        ..., description="Единицы измерения полей current_weather"
    )
    current_weather: CurrentWeather = Field(..., description="Текущая погода")
