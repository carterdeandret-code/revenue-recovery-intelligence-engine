from __future__ import annotations

from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP
import csv
import hashlib
import random
from pathlib import Path


MONEY = Decimal("0.01")
INDUSTRIES = ("Banking", "Mortgage", "Healthcare", "Insurance", "Real Estate")


def money(value: Decimal) -> Decimal:
    return value.quantize(MONEY, rounding=ROUND_HALF_UP)


def generate_fixture(output_dir: Path) -> dict[str, str]:
    output_dir.mkdir(parents=True, exist_ok=True)
    accounts = [
        ("A-001", "Banking", "2025-01-01", "2026-01-05", "500.00", "OPEN", "LOW"),
        ("A-002", "Banking", "2025-01-02", "2026-01-05", "500.00", "OPEN", "LOW"),
        ("A-003", "Healthcare", "2025-01-03", "2026-01-01", "750.25", "OPEN", "MEDIUM"),
        ("A-004", "Mortgage", "2025-01-04", "2026-01-10", "120.00", "INACTIVE", "HIGH"),
        ("A-005", "Insurance", "2025-01-05", "2026-01-02", "0.01", "OPEN", "LOW"),
    ]
    analysts = [
        ("AN-1", "Analyst 1", "Banking", 480, 50.00),
        ("AN-2", "Analyst 2", "Banking", 480, 50.00),
        ("AN-3", "Analyst 3", "Healthcare", 240, 40.00),
        ("AN-4", "Analyst 4", "Mortgage", 0, 35.00),
    ]
    return {
        "accounts.csv": _write_csv(output_dir / "accounts.csv",
            ("account_id", "industry", "account_open_date", "recovery_deadline",
             "outstanding_balance", "status", "risk_level"), accounts),
        "analysts.csv": _write_csv(output_dir / "analysts.csv",
            ("analyst_id", "analyst_name", "specialization", "daily_capacity_minutes", "hourly_cost"), analysts),
    }


def generate_synthetic(output_dir: Path, seed: int, record_count: int, reference_date: str) -> dict[str, str]:
    rng = random.Random(seed)
    output_dir.mkdir(parents=True, exist_ok=True)
    ref = date.fromisoformat(reference_date)
    accounts = []
    for index in range(1, record_count + 1):
        industry = INDUSTRIES[rng.randrange(len(INDUSTRIES))]
        age = rng.randint(30, 730)
        opened = ref - timedelta(days=age)
        deadline = ref + timedelta(days=rng.randint(1, 90))
        balance = money(Decimal(str(rng.randint(100, 250000))) / Decimal("100"))
        accounts.append((f"A-{index:08d}", industry, opened.isoformat(), deadline.isoformat(),
                         f"{balance:.2f}", "OPEN", rng.choice(("LOW", "MEDIUM", "HIGH"))))
    analysts = [
        (f"AN-{index:03d}", f"Analyst {index}", industry,
         480, "50.00")
        for index, industry in enumerate(INDUSTRIES, start=1)
        for _ in range(4)
    ]
    return {
        "accounts.csv": _write_csv(output_dir / "accounts.csv",
            ("account_id", "industry", "account_open_date", "recovery_deadline",
             "outstanding_balance", "status", "risk_level"), accounts),
        "analysts.csv": _write_csv(output_dir / "analysts.csv",
            ("analyst_id", "analyst_name", "specialization", "daily_capacity_minutes", "hourly_cost"), analysts),
    }


def _write_csv(path: Path, header: tuple[str, ...], rows) -> str:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    return digest


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()
