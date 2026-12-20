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



def test_add_assigns_incrementing_ids(tracker):
    first = tracker.add(50.0, "food", "lunch", date(2026, 12, 20))
    second = tracker.add(120.0, "food", "dinner", date(2027, 2, 14))

    assert first.id == 1
    assert second.id == 2


def test_add_stores_expense(tracker):
    tracker.add(50.0, "food", "lunch", date(2026, 12, 20))

    assert len(tracker.expenses) == 1
    assert tracker.expenses[0]["category"] == "food"
    assert tracker.expenses[0]["date"] == "2026-12-20"   # stored as text, not a date object


def test_delete_removes_expense(tracker):
    first = tracker.add(50.0, "food", "lunch", date(2026, 12, 20))
    second = tracker.add(100.0, "snacks", "dinner", date(2026, 12, 21))

    tracker.delete(first.id)

    assert len(tracker.expenses) == 1
    assert tracker.expenses[0]["id"] == second.id


def test_delete_unknown_id_raises(tracker):
    with pytest.raises(InvalidIDError):
        tracker.delete(99)


def test_data_survives_reload(tmp_path):
    path = str(tmp_path / "test.json")

    first_tracker = ExpenseTracker(path)
    first_tracker.add(50.0, "food", "lunch", date(2026, 12, 20))

    second_tracker = ExpenseTracker(path)

    assert len(second_tracker.expenses) == 1
    assert second_tracker.expenses[0]["category"] == "food"


def test_delete_is_saved(tmp_path):
    path = str(tmp_path / "test.json")

    first_tracker = ExpenseTracker(path)
    expense = first_tracker.add(50.0, "food", "lunch", date(2026, 12, 20))
    first_tracker.delete(expense.id)

    second_tracker = ExpenseTracker(path)

    assert second_tracker.expenses == []


def test_id_is_highest_plus_one_after_deleting_last(tracker):
    tracker.add(50.0, "food", "lunch", date(2026, 12, 20))
    second = tracker.add(100.0, "snacks", "dinner", date(2026, 12, 21))
    tracker.delete(second.id)

    new = tracker.add(10.0, "tea", "chai", date(2026, 12, 22))
    assert new.id == 2


def test_id_is_not_reused_after_deleting_a_middle_one(tracker):
    first = tracker.add(50.0, "food", "lunch", date(2026, 12, 20))
    tracker.add(100.0, "snacks", "dinner", date(2026, 12, 21))
    tracker.add(30.0, "travel", "bus", date(2026, 12, 22))
    tracker.delete(first.id)

    new = tracker.add(10.0, "tea", "chai", date(2026, 12, 23))
    assert new.id == 4