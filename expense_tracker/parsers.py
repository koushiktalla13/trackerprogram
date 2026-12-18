from datetime import datetime,date
import math

from expense_tracker.exceptions import (
    ExpenseError, InvalidAmountError, InvalidCategoryError, InvalidDateError, InvalidIDError
)

def parse_amount(text):
    try:
        amount = float(text)
    except ValueError:
        raise InvalidAmountError("Amount must be a number.")
    if not math.isfinite(amount):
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
