from core.config import Settings
from core.models import Order, Point
from core.pricing import (
    DistanceBasedStrategy,
    FlatRateStrategy,
    PricingStrategy,
    RandomPriceStategy,
)

strategy_map: dict[str, type[PricingStrategy]] = {
    "default": DistanceBasedStrategy,
    "flat_rate": FlatRateStrategy,
    "random_rate": RandomPriceStategy,
}


if __name__ == "__main__":
    point_a = Point(latitude=30.323471, longitude=59.934525)
    point_b = Point(latitude=30.32335, longitude=59.93428)
    order = Order(point_a=point_a, point_b=point_b)

    settings = Settings()
    pricing_strategy = strategy_map[settings.pricing_strategy_name]()
    price = pricing_strategy.calculate(order)
    print(price)
