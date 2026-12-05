import math
import random

from pydantic import BaseModel, Field


class Point(BaseModel):
    "Модель точки на карте"

    longitude: float = Field(..., description="Долгота")
    latitude: float = Field(..., description="Широта")

    def distance_to(self, other: "Point") -> float:
        """Расстояние между точками по гаверсинусу, км."""
        earth_radius = 6371.0
        # Переводим градусы в радианы
        phi1 = math.radians(self.latitude)
        phi2 = math.radians(other.latitude)
        dphi = math.radians(other.latitude - self.latitude)
        dlambda = math.radians(other.longitude - self.longitude)

        # Формула гаверсинуса
        a = (
            math.sin(dphi / 2) ** 2
            + math.cos(phi1) * math.cos(phi2) * math.sin(dlambda / 2) ** 2
        )
        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

        return earth_radius * c


class Order(BaseModel):
    point_a: Point = Field(..., description="Начальная точка маршрута")
    point_b: Point = Field(..., description="Конечная точка маршрута")

    @property
    def distance(self) -> float:
        """Вычисляет расстояние между двумя точками в километрах."""
        return self.point_a.distance_to(self.point_b)


class Car(BaseModel):
    order: Order = Field(..., description="Заказ")
    driver_name: str = Field(..., description="Имя водителя")
    car_icon: str = Field(..., description="Иконка машины")

    _bar_length: int = 40
    _speed: float = 0
    _is_started = False
    _covered_distance: float = 0
    _finish_time: int = 0

    def drive(self):
        """Передвигает машину на один шаг вперёд"""
        if self.is_finished:
            return

        self._is_started = True
        distance_step = self.speed / 3600  # km/h -> km/sec

        self._covered_distance += distance_step
        self._finish_time += 1

    def set_bar_length(self, len: int = 40):
        self._bar_length = len

    @property
    def is_finished(self) -> bool:
        return self._covered_distance >= self.order.distance

    @property
    def speed(self) -> float:
        if self.is_finished or not self._is_started:
            return 0
        speed_change_chance = 0.5

        if random.random() < speed_change_chance:
            self._speed = random.uniform(30, 200)

        return round(self._speed, 2)

    @property
    def finish_time(self) -> float:
        return self._finish_time

    @property
    def get_progress_bar(self) -> str:
        """Прогресс заезда машинки справа налево."""

        progress = self._covered_distance / self.order.distance
        track = ["-"] * self._bar_length
        car_pos_x = (
            self._bar_length
            - 1
            - min(int(progress * self._bar_length), self._bar_length - 1)
        )
        track[car_pos_x] = self.car_icon
        max_icon_length = 4
        progress_bar = "".join(track).ljust(self._bar_length + max_icon_length)
        return progress_bar


class SpeedConfig(BaseModel):
    minimal: float = Field(default=30, ge=0, description="Минимальная скорость")
    maxmal: float = Field(default=200, ge=0, description="Максимальная скорость")
    speed_change_chance: float = Field(
        default=0.15, ge=0, le=1, description="Вероятность изменения скорости"
    )
