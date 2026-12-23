import unittest
from rules import can_create, order_status

LIMIT_CASES = [
    (6, 120, True),  # TC1
    (7, 120, False),  # TC2
]
SPECIAL_CASES = [
]


class GroupOrderTests(unittest.TestCase):
    def test_limit(self):
        for people, total, expected in LIMIT_CASES:
            with self.subTest(people=people):
                self.assertEqual(can_create(people, total), expected)
