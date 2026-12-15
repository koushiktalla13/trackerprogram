from datetime import datetime, date, time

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
            "date": self.date
        }


class ExpenseTracker:
    def __init__(self):
        self.expenses = []
        self.next_id = 1

    def add(self):
        try:
            amount = int(input("Enter amount: "))
        except ValueError:
            print("This is not a number.")
            return
        category = input("Enter category: ")
        note = input("Enter note: ")
        date_str = input("Enter date (DD-MM-YYYY): ")
        try:
            if date_str == "":
                date = date.today()
            else:
                date = datetime.strptime(date_str, "%d-%m-%Y").date()
        except ValueError:
            print("Use the format DD-MM-YYYY")
            return

        details = Expense(self.next_id, amount, category, note, date)

        self.expenses.append(details.to_dict())
        self.next_id += 1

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
                return
        print("ID not found.")

    def exit(self):
        print("Exited.")

def main():
    tracker = ExpenseTracker()

    while True:
        operation = input("1. Add\n2. List\n3. Delete\n4. Exit")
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