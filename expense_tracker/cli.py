from expense_tracker.exceptions import (
    ExpenseError, InvalidAmountError, InvalidCategoryError, InvalidDateError, InvalidIDError
)

from expense_tracker.models import Expense
from expense_tracker.service import ExpenseTracker

from expense_tracker.parsers import (
    parse_amount, parse_category, parse_date
)

def main():
    tracker = ExpenseTracker()

    while True:
        operation = input("1. Add\n2. List\n3. Delete\n4. Exit\n")
        match operation:
            case "1":
                while True:
                    try:
                        amount = parse_amount(input("Enter amount: "))
                        break
                    except InvalidAmountError as error:
                        print(error)

                while True:
                    try:
                        category = parse_category(input("Enter category: "))
                        break
                    except InvalidCategoryError as error:
                        print(error)

                note = input("Enter note: ")

                while True:
                    try:
                        expense_date = parse_date(input("Enter date (DD-MM-YYYY, blank = today): "))
                        break
                    except InvalidDateError as error:
                        print(error)

                tracker.add(amount, category, note, expense_date)
                print("Saved.")

            case "2":
                tracker.list()

            case "3":
                try:
                    expense_id = int(input("Enter ID to delete: "))
                    tracker.delete(expense_id)
                except ValueError:
                    print("Please enter a valid ID.")
                except ExpenseError as error:
                    print(error)

            case "4":
                tracker.exit()
                break
            
            case _:
                print("Invalid choice. Please choose a number from 1 to 4.")

if __name__ == "__main__":
    main()