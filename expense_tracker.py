"""
Expense Tracker
DecodeLabs Industrial Training Kit - Python Programming, Project 2

Continuously reads expense amounts from the user, adds them to a running
total using the accumulator pattern (total = total + new_expense), and
displays the Total Spent when the user is done.

Usage:
    python expense_tracker.py
"""

from decimal import Decimal, InvalidOperation

CURRENCY = "₹"  # change to "$", "€", etc. if you like
EXIT_COMMANDS = {"done", "q", "quit", "exit"}


def read_expense(prompt: str):
    """Ask for one expense. Return a Decimal, or None if the user wants to stop.

    Keeps asking until the input is a valid, positive, finite number
    or an exit command.
    """
    while True:
        raw = input(prompt).strip()

        if raw.lower() in EXIT_COMMANDS:
            return None

        try:
            amount = Decimal(raw)
        except InvalidOperation:
            print("  Invalid input. Enter a number (e.g. 100 or 49.99), or 'done' to finish.")
            continue

        # Decimal accepts strings like "NaN" and "Infinity", so reject them.
        if not amount.is_finite():
            print("  Invalid input. Enter a real number.")
            continue

        if amount <= 0:
            print("  Expense must be greater than zero.")
            continue

        return amount


def print_summary(total: Decimal, expenses: list) -> None:
    """Display the final report."""
    print("\n" + "=" * 32)
    if not expenses:
        print("No expenses were entered.")
    else:
        average = total / len(expenses)
        print(f"Expenses entered : {len(expenses)}")
        print(f"Highest expense  : {CURRENCY}{max(expenses):,.2f}")
        print(f"Average expense  : {CURRENCY}{average:,.2f}")
    print(f"TOTAL SPENT      : {CURRENCY}{total:,.2f}")
    print("=" * 32)


def main() -> None:
    print("=== Expense Tracker ===")
    print("Enter each expense and press Enter. Type 'done' when finished.\n")

    total = Decimal("0")  # the accumulator
    expenses = []

    try:
        while True:
            amount = read_expense(f"Expense #{len(expenses) + 1}: ")
            if amount is None:
                break

            total = total + amount  # accumulator pattern
            expenses.append(amount)
            print(f"  Added {CURRENCY}{amount:,.2f} | Running total: {CURRENCY}{total:,.2f}")
    except (KeyboardInterrupt, EOFError):
        print("\n\nInput ended early.")

    print_summary(total, expenses)


if __name__ == "__main__":
    main()
