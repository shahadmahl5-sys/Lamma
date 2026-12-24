from rules import can_create, order_status

LIMIT_CASES = [
    ((6, 100), True),   # TC1
    ((7, 100), False),  # TC2
]

SPECIAL_CASES = [
    ((100,), "ready"),   # TC3
    ((99,), "on_hold"),  # TC4
]

def test_limits():
    for args, expected in LIMIT_CASES:
        assert can_create(*args) == expected, args

def test_special():
    for args, expected in SPECIAL_CASES:
        assert order_status(*args) == expected, args
