# Canonical synthetic data dictionary

## accounts.csv

| Field | Type | Required | Description |
|---|---|---|---|
| account_id | string | yes | Stable synthetic identifier |
| industry | enum | yes | One of the five project industries |
| account_open_date | ISO-8601 date | yes | Synthetic account opening date |
| recovery_deadline | ISO-8601 date | yes | Latest scheduled recovery date |
| outstanding_balance | decimal(14,2) | yes | Synthetic unpaid balance |
| status | enum | yes | Account status |
| risk_level | enum | yes | LOW, MEDIUM, or HIGH |

## analysts.csv

| Field | Type | Required | Description |
|---|---|---|---|
| analyst_id | string | yes | Stable synthetic identifier |
| analyst_name | string | yes | Synthetic display name |
| specialization | enum | yes | Analyst industry specialization |
| daily_capacity_minutes | integer | yes | Positive daily work minutes |
| hourly_cost | decimal(14,2) | yes | Synthetic labor cost per hour |

Financial values use decimal minor-unit arithmetic in the allocation module.
The public pipeline currently derives a simulated gross recovery as 80 percent
of outstanding balance for demonstration; this is not a claim about real recovery.
