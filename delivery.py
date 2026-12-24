from decimal import Decimal


def split_delivery(fee, people):
    """Divide whole halalas, assigning any remainder in sign-up order."""
    if not fee.is_finite() or not 0 <= fee <= 10**9 or fee != fee.quantize(Decimal(".01")):
        raise ValueError("Invalid delivery fee")
    if not 2 <= people <= 6:
        raise ValueError("Invalid group size")
    share, extra = divmod(int(fee * 100), people)
    return [Decimal(share + (i < extra)) / 100 for i in range(people)]
