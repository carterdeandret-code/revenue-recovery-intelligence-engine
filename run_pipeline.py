#!/usr/bin/env python3
from __future__ import annotations

import argparse
import hashlib
import json
import logging
import random
import platform
import subprocess
import sys
import time
from datetime import date, timedelta
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from rrie.allocation import Account, Analyst, allocate
from rrie.config import config_fingerprint, load_config
from rrie.generator import generate_fixture, generate_synthetic, sha256_file
from rrie.reporting import apply_branding


def main() -> int:
    parser = argparse.ArgumentParser(description="Execute the RRIE reproducible pipeline")
    parser.add_argument("--profile", choices=("fixture", "demo", "development", "full"), default="demo")
    parser.add_argument("--company-config", default="config/companies/example_financial.yaml")
    parser.add_argument("--output-dir")
    parser.add_argument("--execute-notebooks", action="store_true",
                        help="Execute notebooks with nbclient; hosted integrations may require credentials")
    args = parser.parse_args()

    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    started = time.perf_counter()
    run_id = hashlib.sha256(f"{time.time_ns()}-{args.profile}".encode()).hexdigest()[:16]
    config = load_config(args.profile, args.company_config)
    output_dir = Path(args.output_dir or config["reporting"]["output_directory"])
    output_dir.mkdir(parents=True, exist_ok=True)
    source_dashboard_dir = Path("dashboards").resolve()
    dashboard_dir = (output_dir / "dashboards").resolve()
    if dashboard_dir == source_dashboard_dir:
        raise ValueError("Output directory would overwrite the public dashboards")
    data_dir = output_dir / "data"
    data_dir.mkdir(parents=True, exist_ok=True)

    logging.info("run_id=%s profile=%s", run_id, args.profile)
    random.seed(config["data"]["seed"])

    if args.profile == "fixture":
        fingerprints = generate_fixture(data_dir)
    else:
        fingerprints = generate_synthetic(
            data_dir, config["data"]["seed"], config["data"]["record_count"],
            config["data"]["reference_date"],
        )

    account_lines = (data_dir / "accounts.csv").read_text().splitlines()
    analyst_lines = (data_dir / "analysts.csv").read_text().splitlines()
    if len(account_lines) < 2 or len(analyst_lines) < 2:
        raise RuntimeError("Generated data is incomplete")

    import csv
    with (data_dir / "accounts.csv").open(newline="", encoding="utf-8") as handle:
        account_rows = list(csv.DictReader(handle))
    with (data_dir / "analysts.csv").open(newline="", encoding="utf-8") as handle:
        analyst_rows = list(csv.DictReader(handle))

    ids = [row["account_id"] for row in account_rows]
    if len(ids) != len(set(ids)):
        raise RuntimeError("Duplicate account identifiers detected")

    accounts = []
    for rank, row in enumerate(sorted(account_rows, key=lambda item: item["account_id"]), start=1):
        accounts.append(Account(
            account_id=row["account_id"],
            industry=row["industry"],
            deadline=date.fromisoformat(row["recovery_deadline"]),
            gross_recovery=Decimal(row["outstanding_balance"]) * Decimal("0.8"),
            processing_minutes=max(30, (rank % 5 + 1) * 30),
            priority_rank=rank,
        ))

    analysts = [
        Analyst(
            analyst_id=row["analyst_id"],
            specialization=row["specialization"],
            daily_capacity_minutes=int(
                config["business_rules"]["analyst_capacity_minutes"]
            ),
            hourly_cost=Decimal(row["hourly_cost"]),
            daily_capacity_accounts=int(
                config["business_rules"]["analyst_capacity_accounts"]
            ),
        )
        for row in analyst_rows
    ]
    ref = date.fromisoformat(config["data"]["reference_date"])
    working_days = int(config["business_rules"]["working_days_per_week"])
    dates = [
        ref + timedelta(days=offset)
        for offset in range(60)
        if (ref + timedelta(days=offset)).weekday() < working_days
    ][:30]
    assignments = allocate(
        accounts, analysts, dates,
        enforce_specialization=config["business_rules"]["enforce_specialization"],
        enforce_deadlines=config["business_rules"]["enforce_deadlines"],
        minimum_net_recovery=Decimal(str(config["business_rules"]["minimum_net_recovery"])),
    )

    branded = apply_branding(Path("dashboards"), dashboard_dir, config)

    notebook_status = []
    if args.execute_notebooks:
        for notebook in sorted(Path("notebooks").glob("*.ipynb")):
            logging.info("Executing notebook %s", notebook.name)
            subprocess.run(
                [sys.executable, "-m", "jupyter", "nbconvert", "--execute", "--to", "notebook",
                 "--inplace", str(notebook)],
                check=True,
            )
            notebook_status.append({"notebook": notebook.name, "status": "executed"})
    else:
        notebook_status = [
            {"notebook": notebook.name, "status": "preserved-not-executed"}
            for notebook in sorted(Path("notebooks").glob("*.ipynb"))
        ]

    manifest = {
        "run_id": run_id,
        "status": "success",
        "synthetic_data": True,
        "profile": args.profile,
        "record_count": len(account_rows),
        "assignment_count": len(assignments),
        "dataset_fingerprints": fingerprints,
        "config_fingerprint": config_fingerprint(config),
        "company": config["company"]["name"],
        "dashboards": branded,
        "notebooks": notebook_status,
        "elapsed_seconds": time.perf_counter() - started,
        "python": platform.python_version(),
        "commit": subprocess.run(
            ["git", "rev-parse", "HEAD"], check=True, capture_output=True, text=True
        ).stdout.strip(),
        "git_dirty": bool(subprocess.run(
            ["git", "status", "--porcelain"], check=True, capture_output=True, text=True
        ).stdout),
    }
    (output_dir / "execution_manifest.json").write_text(
        json.dumps(manifest, indent=2, sort_keys=True), encoding="utf-8"
    )
    logging.info("success run_id=%s assignments=%d", run_id, len(assignments))
    logging.info("manifest=%s", output_dir / "execution_manifest.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
