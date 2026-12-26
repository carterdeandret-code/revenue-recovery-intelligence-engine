from __future__ import annotations

from copy import deepcopy
from pathlib import Path
from typing import Any
import hashlib
import json

import yaml

ROOT = Path(__file__).resolve().parents[2]
DEFAULTS = ROOT / "config" / "defaults.yaml"


def _deep_merge(base: dict[str, Any], override: dict[str, Any]) -> dict[str, Any]:
    result = deepcopy(base)
    for key, value in override.items():
        if isinstance(value, dict) and isinstance(result.get(key), dict):
            result[key] = _deep_merge(result[key], value)
        else:
            result[key] = deepcopy(value)
    return result


def load_config(profile: str = "demo", company_config: str | None = None) -> dict[str, Any]:
    with DEFAULTS.open("r", encoding="utf-8") as handle:
        config = yaml.safe_load(handle)

    profile_path = ROOT / "config" / "profiles" / f"{profile}.yaml"
    if not profile_path.exists():
        raise ValueError(f"Unknown execution profile: {profile}")
    with profile_path.open("r", encoding="utf-8") as handle:
        config = _deep_merge(config, yaml.safe_load(handle))

    if company_config:
        path = Path(company_config)
        if not path.is_absolute():
            path = ROOT / path
        if not path.exists():
            raise ValueError(f"Company configuration not found: {path}")
        with path.open("r", encoding="utf-8") as handle:
            config = _deep_merge(config, yaml.safe_load(handle))

    validate_config(config)
    return config


def validate_config(config: dict[str, Any]) -> None:
    data = config["data"]
    rules = config["business_rules"]
    if data["mode"] not in {"synthetic", "real"}:
        raise ValueError("data.mode must be 'synthetic' or 'real'")
    if data["mode"] == "real":
        raise ValueError("Real-data execution is not enabled in this public implementation")
    if not isinstance(data["seed"], int) or isinstance(data["seed"], bool):
        raise ValueError("data.seed must be an integer")
    if not isinstance(data["record_count"], int) or isinstance(data["record_count"], bool):
        raise ValueError("data.record_count must be an integer")
    if data["record_count"] < 1:
        raise ValueError("data.record_count must be positive")
    if rules["analyst_capacity_minutes"] <= 0:
        raise ValueError("business_rules.analyst_capacity_minutes must be positive")
    if rules["analyst_capacity_accounts"] <= 0:
        raise ValueError("business_rules.analyst_capacity_accounts must be positive")
    if rules["working_days_per_week"] not in range(1, 8):
        raise ValueError("business_rules.working_days_per_week must be 1 through 7")
    if rules["minimum_net_recovery"] < 0:
        raise ValueError("business_rules.minimum_net_recovery must be non-negative")

    for color_name in ("primary_color", "secondary_color", "accent_color", "background_color", "text_color"):
        color = config["branding"][color_name]
        if not isinstance(color, str) or not color.startswith("#") or len(color) != 7:
            raise ValueError(f"branding.{color_name} must be a hex color")


def config_fingerprint(config: dict[str, Any]) -> str:
    canonical = json.dumps(config, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(canonical).hexdigest()
