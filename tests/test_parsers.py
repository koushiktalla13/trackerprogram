from datetime import datetime, date
import pytest
from expense_tracker.exceptions import (
    ExpenseError, InvalidAmountError, InvalidCategoryError, InvalidDateError
)
import expense_tracker.parsers as parsers

@pytest.mark.parametrize("text", ["abc", "xyz", "-50", "0", "nan", "inf"])
def test_invalid_parse_amount(text):
    with pytest.raises(InvalidAmountError):
        parsers.parse_amount(text)


@pytest.mark.parametrize("text", ["100", "50.0", "10.0", " 50.0 "])
def test_valid_parse_amount(text):
    assert parsers.parse_amount(text)


@pytest.mark.parametrize("text", ["", "   ", "\t"])
def test_invalid_parse_category(text):
    with pytest.raises(InvalidCategoryError):
        parsers.parse_category(text)


@pytest.mark.parametrize("text", ["Lunch", "breakfast", "  Lunch  "])
def test_valid_parse_category(text):
    assert parsers.parse_category(text)


@pytest.mark.parametrize("dates", ["129321", "2027-12-12", "12092007", "31-14-1321"])
def test_invalid_parse_date(dates):
    with pytest.raises(InvalidDateError):
        parsers.parse_date(dates)


@pytest.mark.parametrize("dates", ["12-09-2007", "31-05-2031"])
def test_valid_parse_date(dates):
    assert parsers.parse_date(dates)