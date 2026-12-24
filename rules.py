def can_create(people, total_sar):
    return 2 <= people <= 6 and total_sar >= 100


def order_status(total_sar):
    if total_sar >= 100:
        return "ready"
    return "on_hold"
