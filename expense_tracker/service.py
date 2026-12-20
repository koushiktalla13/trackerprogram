import json
import os
from datetime import datetime, date

from expense_tracker.models import Expense
from expense_tracker.exceptions import (
    ExpenseError, InvalidAmountError, InvalidCategoryError, InvalidDateError, InvalidIDError
)

class ExpenseTracker:
    def __init__(self, filename="expenses.json"):
        self.filename = filename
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
