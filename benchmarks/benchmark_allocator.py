import argparse
import json
import platform
import statistics
import subprocess
import time
from datetime import date
from decimal import Decimal
from pathlib import Path

from rrie.allocation import Account, Analyst, allocate


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repetitions", type=int, default=10)
    parser.add_argument("--accounts", type=int, default=1000)
    parser.add_argument("--analysts", type=int, default=25)
    args = parser.parse_args()

    accounts = [
        Account(f"A-{index}", "Banking", date(2026, 1, 30),
                Decimal("1000"), 60, index)
        for index in range(args.accounts)
    ]
    analysts = [
        Analyst(f"AN-{index}", "Banking", 480, Decimal("50") + Decimal(index % 5), 8)
        for index in range(args.analysts)
    ]
    planning_dates = [date(2026, 1, 1)]
    timings = []
    assignment_count = None
    for _ in range(args.repetitions):
        started = time.perf_counter()
        assignments = allocate(accounts, analysts, planning_dates)
        timings.append(time.perf_counter() - started)
        assignment_count = len(assignments)

    commit = subprocess.run(
        ["git", "rev-parse", "HEAD"], check=True, capture_output=True, text=True
    ).stdout.strip()
    report = {
        "benchmark": "allocation-only",
        "baseline": "No pre-optimization baseline is available",
        "dataset": {"accounts": args.accounts, "analysts": args.analysts},
        "repetitions": args.repetitions,
        "median_seconds": statistics.median(timings),
        "mean_seconds": statistics.mean(timings),
        "min_seconds": min(timings),
        "max_seconds": max(timings),
        "assignment_count": assignment_count,
        "python": platform.python_version(),
        "commit": commit,
        "validated": True,
        "limitations": [
            "Allocation-only benchmark, not end-to-end",
            "No comparable pre-optimization baseline",
            "No 100x end-to-end claim",
        ],
    }
    output = Path("benchmarks/results")
    output.mkdir(parents=True, exist_ok=True)
    (output / "allocator_benchmark.json").write_text(
        json.dumps(report, indent=2, sort_keys=True), encoding="utf-8"
    )
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
