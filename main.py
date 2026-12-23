from decimal import Decimal, DecimalException
from delivery import split_delivery
from rules import can_create, order_status


def amount(prompt):
    value = Decimal(input(prompt))
    if not value.is_finite() or not 0 <= value <= 10**9 or value != value.quantize(Decimal(".01")):
        raise ValueError
    return value


def main():
    print("Lamma | Group order")
    people = int(input("Number of people (2-6): "))
    if not 2 <= people <= 6:
        print("Rejected. A group needs 2 to 6 people.")
        return
    items = [amount(f"Person {i+1} food (SAR): ") for i in range(people)]
    if not can_create(people, sum(items)):
        print("Rejected. Food must total at least 100 SAR.")
        return
    fee = amount("Delivery fee (SAR): ")
    while True:
        total = sum(items)
        print(f"Food: {total:.2f} SAR | {order_status(total)}")
        for i, share in enumerate(split_delivery(fee, len(items)), 1):
            print(f"Person {i}: delivery {share:.2f} SAR, total {items[i-1]+share:.2f} SAR")
        choice = input("Leaving person number, or Enter to finish: ").strip()
        if not choice:
            return
        index = int(choice) - 1
        if not 0 <= index < len(items):
            raise ValueError
        items.pop(index)
        if len(items) < 2:
            print("on_hold | A group needs at least two people.")
            return


if __name__ == "__main__":
    try:
        main()
    except (ValueError, DecimalException, EOFError):
        print("Invalid input. Use a valid person number and nonnegative SAR amounts with up to two decimal places.")
