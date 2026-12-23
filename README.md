# Lamma

## About
Lamma helps students check a group food order and divide delivery costs when someone leaves.

## How to use it
1. Run `python main.py` with Python 3.9 or newer and enter the group size (2 to 6).
2. Enter each student's food cost in SAR. If the subtotal reaches 100 SAR, enter the delivery fee.
3. Read each share. Enter the number of a departing student to recalculate, or press Enter to finish.

For example, enter 3, then 60, 40 and 20, then 12 for delivery. If person 3 leaves, the food subtotal stays eligible at 100 SAR. The remaining students each pay 6 SAR for delivery.

Delivery never counts toward the minimum. If a fee cannot be divided exactly, the first participants each cover one extra halala until the remainder is paid. A group with only one person goes on hold.

## How to add a change
1. Open an issue and create a branch with your name from it.
2. Commit the change, run `python test_rules.py`, and open a pull request using the template.
3. Ask a teammate to review, approve and merge it after the tests pass.

## Team
- Shahad Alharbi (@shahadmahl5-sys) is the Product Owner.
- Sultana Alkhalifah (@Sultanakhalefa-dot) is the Software Developer.
- Deema Almohaimeed (@Deema9783) is the QA Tester.
- Lujain Hamdi (@p44jgsdsz9-wq) is the QA Engineer.
