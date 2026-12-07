from collections.abc import Iterable
from dataclasses import dataclass


@dataclass(frozen=True)
class Order:
    order_id: str
    total_cents: int


def total_cents(orders: Iterable[Order]) -> int:
    return sum(order.total_cents for order in orders)
