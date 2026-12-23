"""Group order policies. Amounts are in SAR."""
from decimal import Decimal


def valid_amount(value):
    return (type(value) in (int, float, Decimal)
            and Decimal(str(value)).is_finite() and value >= 0)


def can_create(people, total_sar):
    return (type(people) is int and 2 <= people <= 6
            and valid_amount(total_sar) and total_sar >= 100)


def order_status(total_sar):
    if not valid_amount(total_sar):
        raise ValueError("Invalid subtotal")
    return "ready" if total_sar >= 100 else "on_hold"
