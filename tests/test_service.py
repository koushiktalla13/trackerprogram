import pytest
from datetime import datetime, date

from expense_tracker.models import Expense
from expense_tracker.service import ExpenseTracker
from expense_tracker.exceptions import (
    InvalidIDError
)

@pytest.fixture
def tracker(tmp_path):
    return ExpenseTracker(str(tmp_path/"test.json"))


def test_add(tracker):
    first = tracker.add(50.0, "food", "lunch", date(2026, 12, 20))
    assert first.id == 1

    second = tracker.add(120.0, "food", "dinner", date(2027,2,14))
    assert second.id == 2