import json
import os
from datetime import datetime, date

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

    def add(self):
        try:
            amount = float(input("Enter amount: "))
            if amount <= 0:
                print("Amount must be greater than 0.")
                return
        except ValueError:
            print("This is not a number.")
            return
        category = input("Enter category: ")
        note = input("Enter note: ")
        date_str = input("Enter date (DD-MM-YYYY): ")
        try:
            if date_str == "":
                expense_date = date.today()
            else:
                expense_date = datetime.strptime(date_str, "%d-%m-%Y").date()
        except ValueError:
            print("Use the format DD-MM-YYYY")
            return

        details = Expense(self.next_id, amount, category, note, expense_date)

        self.expenses.append(details.to_dict())
        self.next_id += 1
        self._save()

    def list(self):
        if not self.expenses:
            print("No expenses.")
            return
        for item in self.expenses:
            print(f"ID: {item['id']} | ₹{item['amount']} | {item['category']} | {item['note']} ({item['date']})")

    def delete(self):
        try:
            id_to_delete = int(input("Enter ID of expense you desire to be deleted: "))
        except ValueError:
            print("ID must be a number.")
            return
        
        for item in self.expenses:
            if item["id"] == id_to_delete:
                self.expenses.remove(item)
                print("Item removed.")
                self._save()
                return
        print("ID not found.")
        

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
                tracker.add()
            case "2":
                tracker.list()
            case "3":
                tracker.delete()
            case "4":
                tracker.exit()
                break
            case _:
                print("Invalid choice. Please choose a number from 1 to 4.")

if __name__ == "__main__":
    main()