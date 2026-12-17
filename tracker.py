import json
import os
from datetime import datetime, date

class ExpenseError(Exception):
    """Base error for all the errors in the program."""

class InvalidAmountError(ExpenseError):
    pass

class InvalidDateError(ExpenseError):
    pass

class InvalidCategoryError(ExpenseError):
    pass

class InvalidIDError(ExpenseError):
    pass

def parse_amount(text):
    try:
        amount = float(text)
    except ValueError:
        raise InvalidAmountError("Amount must be a number.")
    if amount <= 0:
        raise InvalidAmountError("Amount must be greater than 0.")
    return amount


def parse_category(text):
    category = text.strip()
    if not category:
        raise InvalidCategoryError("Category cannot be empty.")
    return category


def parse_date(text):
    if text == "":
        return date.today()
    try:
        return datetime.strptime(text, "%d-%m-%Y").date()
    except ValueError:
        raise InvalidDateError("Enter date in the format DD-MM-YYYY")

class Expense:
    def __init__(self, id, amount, category, note, date):
        self.id = id
        self.amount = amount
        self.category = category
        self.note = note
        self.date = date

    def to_dict(self):
        return {
            "id": self.id,
            "amount": self.amount,
            "category": self.category,
            "note": self.note,
            "date": self.date.isoformat()
        }


class ExpenseTracker:
    def __init__(self):
        self.filename = "expenses.json"
        self.expenses = []
        self.next_id = 1
        self._load()

    def add(self, amount, category, note, expense_date):
        details = Expense(self.next_id, amount, category, note, expense_date)

        self.expenses.append(details.to_dict())
        self.next_id += 1
        self._save()
        return details

    def list(self):
        if not self.expenses:
            print("No expenses.")
            return
        for item in self.expenses:
            print(f"ID: {item['id']} | ₹{item['amount']} | {item['category']} | {item['note']} ({item['date']})")

    def delete(self, id_to_delete):
        for item in self.expenses:
            if item["id"] == id_to_delete:
                self.expenses.remove(item)
                print("Item removed.")
                self._save()
                return
        raise InvalidIDError("ID not found.")
        

    def exit(self):
        self._save()
        print("Exited.")

    def _save(self):
        with open(self.filename, "w") as file:
            json.dump(self.expenses, file, indent=2)

    def _load(self):
        try:
            with open(self.filename, "r") as file:
                self.expenses = json.load(file)
        except FileNotFoundError:
            self.expenses = []
        except json.JSONDecodeError:
            os.replace(self.filename, self.filename+".bak")
            print("Data file is damaged. Saved a copy as expenses.json.bak. Starting empty.")
            self.expenses = []

        if self.expenses:
            self.next_id = max(item["id"] for item in self.expenses) + 1
        else:
            self.next_id = 1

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