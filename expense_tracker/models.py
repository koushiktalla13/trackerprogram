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
