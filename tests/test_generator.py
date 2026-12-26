from pathlib import Path
import csv

from rrie.generator import generate_fixture, generate_synthetic


def test_fixture_has_edge_cases(tmp_path):
    files = generate_fixture(tmp_path)
    with (tmp_path / "accounts.csv").open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    ids = [row["account_id"] for row in rows]
    assert len(ids) == len(set(ids))
    assert any(row["status"] == "INACTIVE" for row in rows)
    assert any(row["outstanding_balance"] == "0.01" for row in rows)
    assert len(files) == 2


def test_synthetic_generation_is_repeatable(tmp_path):
    first = tmp_path / "first"
    second = tmp_path / "second"
    a = generate_synthetic(first, 42, 100, "2026-01-01")
    b = generate_synthetic(second, 42, 100, "2026-01-01")
    assert (first / "accounts.csv").read_bytes() == (second / "accounts.csv").read_bytes()
    assert a["accounts.csv"] == b["accounts.csv"]
