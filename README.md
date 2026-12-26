# Revenue Recovery Intelligence Engine (RRIE)

**Predictive Analytics and Financial Decision Intelligence**

Developed by DeAndre Carter. AI-assisted development, with human-directed
implementation, troubleshooting, validation, and publication.

RRIE is an analytical framework that combines synthetic financial data,
statistical analysis, predictive machine learning, capacity-constrained
account allocation, and executive dashboards. It is not a claim of realized
business performance. All financial results and organizations are synthetic
unless explicitly replaced by an authorized real-data integration.

## Public analytical assets

| Notebook | Purpose |
|---|---|
| [Synthetic data generation](notebooks/RRIE_01_Synthetic_Data_Generation.ipynb) | Reproducible synthetic populations |
| [Data engineering](notebooks/RRIE_02_Data_Engineering_Integration.ipynb) | MongoDB/PostgreSQL integration |
| [Statistics and ML](notebooks/RRIE_03_Statistical_Analysis_and_Machine_Learning.ipynb) | Temporal ML and validation |
| [Decision intelligence](notebooks/RRIE_04_Decision_Intelligence_and_Optimization.ipynb) | Allocation and strategy benchmarks |
| [Business intelligence](notebooks/RRIE_05_Business_Intelligence_and_Reporting.ipynb) | Executive dashboards |

The five original dashboard files remain directly accessible in `dashboards/`.
The pipeline also creates isolated branded copies beneath `outputs/`.

## Quick start

Python 3.11 or 3.12 is supported. Use a virtual environment.

```bash
python -m venv .venv
. .venv/bin/activate
python -m pip install -e ".[test]"
pytest tests/ -v
python run_pipeline.py --profile fixture --company-config config/companies/example_financial.yaml
python run_pipeline.py --profile fixture --company-config config/companies/example_healthcare.yaml
```

Demo and development examples:

```bash
python run_pipeline.py --profile demo --company-config config/companies/example_financial.yaml
python run_pipeline.py --profile development --company-config config/companies/example_healthcare.yaml
```

The full profile targets approximately 2.25 million records. Notebook execution
is optional because the original notebooks require hosted database credentials:

```bash
python run_pipeline.py --profile demo --execute-notebooks
```

Do not enable notebook execution in CI unless all required credentials and
services are explicitly configured.

## Architecture

```mermaid
flowchart LR
  A[Profiles and company YAML] --> B[Deterministic fixture/data generator]
  B --> C[Validation and allocation module]
  C --> D[Branded dashboard copies]
  C --> E[Execution and artifact manifest]
  F[Existing notebooks] -. optional execution .-> E
  G[MongoDB/PostgreSQL] -. cloud/local integration .-> F
```

Core package modules are under `src/rrie/`. Existing analytical notebooks remain
the published reference implementation and public education assets.

## Company customization

Two fictional profiles demonstrate different industries and terminology:

- `config/companies/example_financial.yaml`
- `config/companies/example_healthcare.yaml`

Branding utilities copy all five dashboards and apply company names and theme
colors. Branding-only changes do not alter allocation inputs or model fixtures.
Business-rule changes are traceable through the configuration fingerprint.

## Local services

```bash
docker compose up -d
```

This host may not support Docker Compose if the plugin is absent. The reference
versions are PostgreSQL 16.6 and MongoDB 7.0.16. Standard fixture tests do not
need these services.

## Validation and benchmark

```bash
pytest tests/ -v
python benchmarks/benchmark_allocator.py --repetitions 10 --accounts 1000 --analysts 25
```

The benchmark is allocation-only. It is not an end-to-end performance result and
does not claim the 100x target is achieved.

See `IMPLEMENTATION_REPORT.md`, `PLAN.md`, `docs/REPRODUCIBILITY.md`,
`docs/DATA_DICTIONARY.md`, and `docs/SECURITY.md`.

## Synthetic data and known limitations

The fixture is deterministic and includes equal-cost analysts, deadlines,
inactive accounts, exhausted capacity, missing specialists, and zero-valued
edge cases. The original notebooks have hosted database dependencies and cannot
be independently executed from this repository alone until credentials and
services are supplied.

No real company endorsement, realized revenue, or production-readiness claim is
made.
