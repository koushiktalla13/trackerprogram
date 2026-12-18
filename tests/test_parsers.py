from datetime import datetime, date
import pytest
from expense_tracker.exceptions import (
    ExpenseError, InvalidAmountError, InvalidCategoryError, InvalidDateError
)
import expense_tracker.parsers as parsers

@pytest.mark.parametrize("text", ["abc", "xyz", "-50", "0", "nan", "inf"])
def test_parse_amount(text):
    with pytest.raises(InvalidAmountError):
        parsers.parse_amount(text)
    assert parsers.parse_amount("500") == 500
    assert parsers.parse_amount("10.0") == 10.0

        

@pytest.mark.parametrize("text", ["", "   ", "\t"])
def test_parse_category(text):
    with pytest.raises(InvalidCategoryError):
        parsers.parse_category(text)
    assert parsers.parse_category("Lunch") == "Lunch"

@pytest.mark.parametrize("dates", ["129321", "2027-12-12", "12092007", "31-14-1321"])
def test_parse_date(dates):
    with pytest.raises(InvalidDateError):
        parsers.parse_date(dates)
    assert parsers.parse_date("12-09-2027") == date(2027,9,12)
    assert parsers.parse_date("") == date.today()