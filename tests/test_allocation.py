from decimal import Decimal
from datetime import date

import pytest

from rrie.allocation import Account, Analyst, allocate


def test_equal_cost_tie_break_is_deterministic():
    accounts = [Account("B", "Banking", date(2026, 1, 2), Decimal("100"), 60, 1)]
    analysts = [
        Analyst("A2", "Banking", 480, Decimal("20"), 1),
        Analyst("A1", "Banking", 480, Decimal("20"), 1),
    ]
    result = allocate(accounts, analysts, [date(2026, 1, 1)])
    assert result[0].analyst_id == "A1"


def test_missing_specialist_returns_no_assignment():
    accounts = [Account("A", "Healthcare", date(2026, 1, 2), Decimal("100"), 60, 1)]
    analysts = [Analyst("A1", "Banking", 480, Decimal("20"), 1)]
    assert allocate(accounts, analysts, [date(2026, 1, 1)]) == []


def test_exact_deadline_boundary_is_allowed():
    account = Account("A", "Banking", date(2026, 1, 1), Decimal("100"), 60, 1)
    analyst = Analyst("A1", "Banking", 480, Decimal("20"), 1)
    assert len(allocate([account], [analyst], [date(2026, 1, 1)])) == 1


def test_invalid_processing_time_fails():
    account = Account("A", "Banking", date(2026, 1, 1), Decimal("100"), 0, 1)
    analyst = Analyst("A1", "Banking", 480, Decimal("20"), 1)
    with pytest.raises(ValueError, match="Invalid processing time"):
        allocate([account], [analyst], [date(2026, 1, 1)])


def test_exhausted_capacity_and_duplicate_accounts():
    accounts = [
        Account("A", "Banking", date(2026, 1, 2), Decimal("100"), 60, 1),
        Account("B", "Banking", date(2026, 1, 2), Decimal("100"), 60, 2),
    ]
    analysts = [Analyst("A1", "Banking", 60, Decimal("20"), 1)]
    result = allocate(accounts, analysts, [date(2026, 1, 1)])
    assert len(result) == 1


def test_duplicate_account_ids_fail():
    accounts = [
        Account("A", "Banking", date(2026, 1, 2), Decimal("100"), 60, 1),
        Account("A", "Banking", date(2026, 1, 2), Decimal("100"), 60, 2),
    ]
    analysts = [Analyst("A1", "Banking", 60, Decimal("20"), 1)]
    with pytest.raises(ValueError, match="Duplicate account"):
        allocate(accounts, analysts, [date(2026, 1, 1)])


def test_non_finite_gross_recovery_fails():
    account = Account("A", "Banking", date(2026, 1, 1), Decimal("NaN"), 60, 1)
    analyst = Analyst("A1", "Banking", 480, Decimal("20"), 1)
    with pytest.raises(ValueError, match="Non-finite gross"):
        allocate([account], [analyst], [date(2026, 1, 1)])


def test_unsorted_dates_are_normalized():
    account = Account("A", "Banking", date(2026, 1, 2), Decimal("100"), 60, 1)
    analyst = Analyst("A1", "Banking", 480, Decimal("20"), 1)
    result = allocate([account], [analyst], [date(2026, 1, 2), date(2026, 1, 1)])
    assert result[0].scheduled_date == date(2026, 1, 1)


def test_duplicate_analyst_ids_fail():
    account = Account("A", "Banking", date(2026, 1, 2), Decimal("100"), 60, 1)
    analysts = [
        Analyst("A1", "Banking", 480, Decimal("20"), 1),
        Analyst("A1", "Banking", 480, Decimal("20"), 1),
    ]
    with pytest.raises(ValueError, match="Duplicate analyst"):
        allocate([account], analysts, [date(2026, 1, 1)])
