# Expense Tracker

A simple command-line program for recording and reviewing your expenses. Data is saved to a local JSON file, so it is still there the next time you run it.

## Features

- Add an expense with an amount, category, note and date
- List all saved expenses
- Delete an expense by its ID
- Input validation with clear error messages
- Automatic saving to `expenses.json`
- Recovery from a damaged data file (a backup copy is kept)

## Requirements

- Python 3.10 or newer (the program uses `match` statements)
- No third-party packages

## Getting started

1. Clone or download this repository.
2. Open a terminal in the project folder (the one that contains `expense_tracker/`).
3. Run:

```
python -m expense_tracker.cli
```

## Usage

The program shows a menu:

```
1. Add
2. List
3. Delete
4. Exit
```

### Add

You are prompted for:

| Field    | Rules                                                      |
|----------|------------------------------------------------------------|
| Amount   | Must be a number greater than 0                            |
| Category | Cannot be empty                                            |
| Note     | Free text, can be left blank                               |
| Date     | `DD-MM-YYYY`. Leave blank to use today's date              |

Invalid input shows an error and asks again.

### List

Prints every expense in this format:

```
ID: 1 | ₹250.0 | Food | Lunch with friends (17-12-2026)
```

If there are no expenses, it prints `No expenses.`

### Delete

Enter the ID shown in the list. An unknown or non-numeric ID shows an error and returns to the menu.

### Exit

Saves and quits.

## Running tests

```
python -m pip install pytest
python -m pytest

```

## Project structure

```
trackerprogram/
├── expense_tracker/
│   ├── __init__.py
│   ├── cli.py          # Menu loop and user interaction
│   ├── service.py      # ExpenseTracker: add, list, delete, load and save
│   ├── models.py       # Expense class
│   ├── parsers.py      # Validation of amount, category and date input
│   └── exceptions.py   # Custom error types
├── expenses.json       # Saved data (created automatically)
└── README.md
```
## Data storage

Expenses are stored in `expenses.json` in the folder you run the program from. IDs are assigned automatically and are never reused while the highest ID still exists.

If the file is corrupted, the program renames it to `expenses.json.bak`, prints a warning and starts with an empty list.

## Possible improvements

- Filter or search expenses by category or date
- Show totals per category or per month
- Edit an existing expense
- Add automated tests