# Withdrawal regression

Start with food amounts of 60, 40 and 20 SAR and delivery of 12 SAR. Remove the third participant. The food subtotal is now 100 SAR. The first two students each owe 6 SAR for delivery.

| Case | Input | Starter | After fix |
| --- | --- | --- | --- |
| TC1 | 6 people, 120 SAR | True | True |
| TC2 | 7 people, 120 SAR | False | False |
| TC3 | 99 SAR left | on_hold | on_hold |
| TC4 | 100 SAR left | on_hold | ready |

Run `python test_rules.py` with both the implementation and tests present. To reproduce issue #1, use the version of rules.py immediately before the Fix commit. The strict comparison on line 18 excludes exactly 100 SAR. After the change, both test methods pass all four cases.
