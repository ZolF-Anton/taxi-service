import random
import time

from core.models import Car, Order, Point


class Race:
    def __init__(self, cars: dict[str, str]):
        self.__cars = self.__align_racers_names(cars)

    def run(self, countdown_seconds: int = 0, race_speed: float = 3.55):
        """Запускаем гонку"""
        cars = self.__generate_cars()
        self.__countdown(cars=cars, seconds=countdown_seconds)

        while not all(car.is_finished for car in cars):
            for car in cars:
                car.drive()

            self.__show_race_state(cars, header="***--==^^^^==--***")
            time.sleep(1 / race_speed)

        self.__show_results(cars=cars)

    @staticmethod
    def __align_racers_names(cars: dict[str, str]):
        """
        У разных гонщиков разная длина имени.
        Этот метод помогает выровнять их имена по наибольшей длине имени гонщика.
        """
        max_racer_name_length = max(map(len, cars))

        for racer_name in list(cars.keys()):
            aligned_racer_name = racer_name.ljust(max_racer_name_length)
            cars[aligned_racer_name] = cars.pop(racer_name)

        return cars

    # Найти самое длинное имя и вернуть его
    # len(max(cars.keys(), key=len))
    # max(map(len, cars))
    # max(len(k) for k in cars)

    def __generate_cars(self) -> list[Car]:
        cars = []

        for driver_name, car_icon in self.__cars.items():
            point_a = Point(
                latitude=random.uniform(0, 0.004), longitude=random.uniform(0, 0.004)
            )
            point_b = Point(
                latitude=random.uniform(0.005, 0.006),
                longitude=random.uniform(0.005, 0.006),
            )
            order = Order(point_a=point_a, point_b=point_b)
            car = Car(driver_name=driver_name, car_icon=car_icon, order=order)
            cars.append(car)

        return cars

    def __show_race_state(self, cars: list[Car], header: str = "") -> None:
        """Демонстрирует прогресс гонки."""
        self.__clear_screen()
        print("🚕 Гонка такси!")
        if header:
            print(header)
            print()
        finished_cars = sorted(
            (car for car in cars if car.is_finished),
            key=lambda car: car.finish_time,
        )
        for index, car in enumerate(cars, start=1):
            end = (
                f"✅ ФИНИШ! {finished_cars.index(car) + 1}-е место"
                if car.is_finished
                else f"Скорость: {car.speed} км/ч"
            )
            print(f"{index}. {car.driver_name} {car.get_progress_bar} {end}")

    @staticmethod
    def __clear_screen() -> None:
        print("\033[H\033[J", end="")

    def __countdown(self, cars: list[Car], seconds: int) -> None:
        """Обратный отсчёт с машинами на старте."""

        for second in range(seconds, 0, -1):
            self.__show_race_state(cars, header=f"🚦 Старт через {second}...")
            time.sleep(1)

    def __show_results(self, cars: list[Car]) -> None:
        """Демонстрируем результат гонки."""

        self.__clear_screen()
        print("🚕 Гонка такси!")
        print("🏆 Финальный результат:")
        print()

        place_icon_map = {1: "🥇", 2: "🥈", 3: "🥉"}

        race_results = sorted(cars, key=lambda car: car.finish_time)
        for place, car in enumerate(race_results, start=1):
            medal_icon = place_icon_map.get(place, f"{place} ")
            print(f"{medal_icon} {car.driver_name} {car.car_icon}")
