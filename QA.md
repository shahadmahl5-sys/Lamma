# Withdrawal Regression

When a participant leaves, the order status depends on the remaining food subtotal.

| Case | Input | Expected result |
| --- | --- | --- |
| TC1 | 6 people, 100 SAR | True |
| TC2 | 7 people, 100 SAR | False |
| TC3 | 100 SAR remaining | ready |
| TC4 | 99 SAR remaining | on_hold |

The original bug used > instead of >=, incorrectly placing an order of exactly 100 SAR on hold.

The fix ensures that orders of exactly 100 SAR are ready.

Run the tests using `python -m pytest test_rules.py`.
