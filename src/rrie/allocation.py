from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from decimal import Decimal
from typing import Iterable


@dataclass(frozen=True)
class Account:
    account_id: str
    industry: str
    deadline: date
    gross_recovery: Decimal
    processing_minutes: int
    priority_rank: int


@dataclass(frozen=True)
class Analyst:
    analyst_id: str
    specialization: str
    daily_capacity_minutes: int
    hourly_cost: Decimal
    daily_capacity_accounts: int = 1


@dataclass(frozen=True)
class Assignment:
    account_id: str
    analyst_id: str
    scheduled_date: date
    minutes: int
    cost: Decimal
    net_recovery: Decimal


def allocate(
    accounts: Iterable[Account],
    analysts: Iterable[Analyst],
    planning_dates: list[date],
    *,
    enforce_specialization: bool = True,
    enforce_deadlines: bool = True,
    minimum_net_recovery: Decimal = Decimal("0"),
) -> list[Assignment]:
    account_list = list(accounts)
    account_ids = [account.account_id for account in account_list]
    if len(account_ids) != len(set(account_ids)):
        raise ValueError("Duplicate account identifiers are not allowed")

    analyst_list = sorted(
        list(analysts),
        key=lambda analyst: (analyst.hourly_cost, analyst.analyst_id),
    )
    analyst_ids = [analyst.analyst_id for analyst in analyst_list]
    if len(analyst_ids) != len(set(analyst_ids)):
        raise ValueError("Duplicate analyst identifiers are not allowed")

    planning_dates = sorted(set(planning_dates))

    queue = sorted(account_list, key=lambda account: (account.priority_rank, account.account_id))
    schedule = {
        (analyst.analyst_id, day): {
            "minutes": analyst.daily_capacity_minutes,
            "accounts": analyst.daily_capacity_accounts,
        }
        for analyst in analyst_list
        for day in planning_dates
    }
    assignments = []

    for account in queue:
        if account.processing_minutes <= 0:
            raise ValueError(f"Invalid processing time for {account.account_id}")
        gross = account.gross_recovery
        if not gross.is_finite():
            raise ValueError(f"Non-finite gross recovery for {account.account_id}")

        for day in planning_dates:
            if enforce_deadlines and day > account.deadline:
                break

            best = None
            for analyst in analyst_list:
                if enforce_specialization and analyst.specialization != account.industry:
                    continue
                cost = (gross * Decimal(0)) + (
                    Decimal(account.processing_minutes) / Decimal(60)
                ) * analyst.hourly_cost
                if not cost.is_finite():
                    raise ValueError(f"Non-finite cost for {account.account_id}")
                net = gross - cost
                if net < minimum_net_recovery:
                    continue

                slot = schedule[(analyst.analyst_id, day)]
                if (
                    slot["minutes"] < account.processing_minutes
                    or slot["accounts"] <= 0
                ):
                    continue

                choice = (cost, analyst.analyst_id, analyst, net)
                if best is None or choice[:2] < best[:2]:
                    best = choice
                if best is not None and cost > best[0]:
                    break

            if best is None:
                continue
            cost, _, analyst, net = best
            slot = schedule[(analyst.analyst_id, day)]
            slot["minutes"] -= account.processing_minutes
            slot["accounts"] -= 1
            assignments.append(Assignment(
                account.account_id, analyst.analyst_id, day,
                account.processing_minutes, cost, net,
            ))
            break
    return assignments
