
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