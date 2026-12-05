from abc import ABC, abstractmethod
from random import randrange

from core.models import Order


class MyAmazingCar(ABC):
    @abstractmethod
    def move(self):
        """Двигает машину вперед."""

    @abstractmethod
    def turn(self, side: str):
        """Поворачивает машину в нужную сторону"""

    @abstractmethod
    def make_noise(self):
        """Бибикает"""


class PricingStrategy(ABC):
    @abstractmethod
    def calculate(self, order: Order) -> float:
        """Рассчитывает стоимость заказа."""


class FlatRateStrategy(PricingStrategy):
    def calculate(self, order: Order) -> float:
        """Рассчитывает фиксированную стоимость заказа."""
        return 200.0


class DistanceBasedStrategy(PricingStrategy):
    def calculate(self, order: Order) -> float:
        """Рассчитывает стоимость заказа в зависимости от расстояния."""
        basic_tariff = 200

        return order.distance * 100 + basic_tariff


class RandomPriceStategy(PricingStrategy):
    def calculate(self, order: Order) -> float:
        """Рассчитывает лучайную стоимость заказа от 200 до 200к."""
        return randrange(200, 200_001)
