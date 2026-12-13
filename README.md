# Expense Tracker

A command-line Python script that reads expenses one at a time, keeps a running total, and displays the **Total Spent**.

Built as **Project 2** of the DecodeLabs Python Programming Industrial Training Kit (Batch 2026).

## Key concept

The **accumulator pattern**: start a variable at zero and keep updating it as new data arrives.

```python
total = Decimal("0")
total = total + new_expense
```

## Features

- Continuous expense entry in a loop, ended by typing `done` (or `q`, `quit`, `exit`)
- Running total shown after every entry
- Input validation: rejects text, empty input, zero, negative numbers, and `NaN`/`Infinity`
- Uses `Decimal` instead of `float`, so sums like `0.1 + 0.2` stay exact
- Final summary: number of expenses, highest, average, and total
- Handles `Ctrl+C` / `Ctrl+D` without crashing

## Requirements

Python 3.6+ (no external libraries).

## Usage

```bash
python expense_tracker.py
```

## Sample run

```
=== Expense Tracker ===
Enter each expense and press Enter. Type 'done' when finished.

Expense #1: 100
  Added ₹100.00 | Running total: ₹100.00
Expense #2: 50
  Added ₹50.00 | Running total: ₹150.00
Expense #3: abc
  Invalid input. Enter a number (e.g. 100 or 49.99), or 'done' to finish.
Expense #3: 20.50
  Added ₹20.50 | Running total: ₹170.50
Expense #4: done

================================
Expenses entered : 3
Highest expense  : ₹100.00
Average expense  : ₹56.83
TOTAL SPENT      : ₹170.50
================================
```

## Customisation

Change the `CURRENCY` constant at the top of `expense_tracker.py` to use a different symbol (for example `"$"`).

## Author

Your Name - [GitHub](https://github.com/your-username)
