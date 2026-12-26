from rrie.config import load_config, config_fingerprint
import pytest


def test_branding_changes_do_not_change_config_fingerprint_calculation():
    financial = load_config("fixture", "config/companies/example_financial.yaml")
    healthcare = load_config("fixture", "config/companies/example_healthcare.yaml")
    assert financial["company"]["name"] != healthcare["company"]["name"]
    assert config_fingerprint(financial) != config_fingerprint(healthcare)


def test_invalid_record_count_types_fail():
    config = load_config("fixture")
    config["data"]["record_count"] = True
    with pytest.raises(ValueError, match="record_count"):
        from rrie.config import validate_config
        validate_config(config)


def test_invalid_account_capacity_fails():
    config = load_config("fixture")
    config["business_rules"]["analyst_capacity_accounts"] = 0
    with pytest.raises(ValueError, match="analyst_capacity_accounts"):
        from rrie.config import validate_config
        validate_config(config)
