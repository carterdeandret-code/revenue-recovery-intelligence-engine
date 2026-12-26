# Reproducibility

RRIE separates synthetic data generation, configuration, allocation, dashboard
branding, and notebook publication. Standard validation uses a deterministic
fixture and does not require MongoDB, PostgreSQL, Google Drive, or credentials.

## Supported environment

- Python 3.11 or 3.12
- Linux, macOS, or Windows; Linux and Docker Compose are the reference environment
- 2 GB RAM for the fixture; the 10,000-record demo requires more
- MongoDB 7.0.16 and PostgreSQL 16.6 for optional local services

## Demonstration

```bash
python -m venv .venv
. .venv/bin/activate
python -m pip install -e ".[test]"
pytest tests/ -v
python run_pipeline.py --profile fixture --company-config config/companies/example_financial.yaml
python run_pipeline.py --profile demo --company-config config/companies/example_healthcare.yaml
```

The result manifests and branded dashboards are written beneath `outputs/`.
Do not treat the generated values as realized revenue or production performance.
