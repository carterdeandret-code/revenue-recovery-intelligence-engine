# Revenue Recovery Intelligence Engine (RRIE)

### Predictive Analytics & Financial Decision Intelligence

**Developed by DeAndre Carter**  
MBA Candidate — Data Analytics | The University of Texas at Tyler  
BBA — Banking & Financial Institutions

---

## Executive Summary

The Revenue Recovery Intelligence Engine (RRIE) is an end-to-end financial data science project designed to improve revenue recovery decisions under operational and workforce constraints.

The engine integrates data engineering, statistical analysis, predictive machine learning, financial optimization, and business intelligence into a unified analytical framework.

Rather than relying exclusively on traditional first-in, first-out (FIFO) account processing, RRIE evaluates recovery probability, financial opportunity, operational costs, and analyst capacity to support financially informed account prioritization.

## Simulated Financial Results

| Performance Indicator | Result |
|---|---:|
| Synthetic financial accounts | 250,000 |
| Historical recovery observations | 236,602 |
| PostgreSQL records | 723,229 |
| Expected net recovery under optimized allocation | $54.00 million |
| Expected recovery uplift over FIFO | 406% |
| Workforce capacity utilization | 95.95% |
| Accounts allocated | 8,328 |
| Business intelligence dashboards exported | 5 |

**All financial results are derived from synthetic data and simulated operational scenarios. These figures do not represent realized client revenue or validated commercial performance.**

## Business Problem

Financial institutions and revenue recovery organizations frequently manage portfolios containing more accounts than their available workforce can process.

Traditional processing strategies may fail to account for differences in recovery probability, outstanding balances, operational expenses, documentation quality, and recovery deadlines.

RRIE addresses the following central question:

**How can an organization allocate limited analytical resources toward financial accounts with the greatest expected net recovery value?**

## System Architecture

```mermaid
flowchart TD
    A[Synthetic Financial Data] --> B[MongoDB Atlas]
    B --> C[Python ETL Pipeline]
    C --> D[Neon PostgreSQL]
    D --> E[Statistical Analysis]
    E --> F[Predictive Machine Learning]
    F --> G[Financial Decision Intelligence]
    G --> H[Capacity-Constrained Optimization]
    H --> I[Business Intelligence and Reporting]
```

## Technical Stack

| Technology | Application |
|---|---|
| Python | Analytical development and automation |
| SQL | Relational querying and validation |
| PostgreSQL / Neon | Structured financial data storage |
| MongoDB Atlas | Raw data storage |
| Google Colab | Computational development environment |
| Pandas and NumPy | Data transformation and numerical analysis |
| SciPy | Statistical hypothesis testing |
| Scikit-learn | Predictive machine learning |
| Matplotlib | Analytical visualization |
| Google Drive | Artifact storage |
| GitHub | Portfolio publication and documentation |

## Project Methodology

### Phase 1 — Project Initialization

Defined the business problem, project scope, analytical objectives, and technical architecture.

### Phase 2 — Database Architecture

Designed a relational financial database incorporating clients, analysts, financial accounts, recovery attempts, and recovery outcomes.

Implemented primary keys, foreign keys, uniqueness constraints, and data integrity controls.

### Phase 3 — Synthetic Data Generation

Generated 250,000 fictional financial accounts across five industries:

- Banking
- Mortgage
- Healthcare
- Insurance
- Real Estate

### Phase 4 — Historical Recovery Simulation

Generated historical recovery observations incorporating financial balances, recovery outcomes, operational costs, documentation quality, and analyst performance.

### Phase 5 — Data Engineering and Integration

Implemented cross-platform data integration between MongoDB Atlas and Neon PostgreSQL.

Engineering practices included:

- Extract, transform, and load pipelines
- Idempotent database operations
- Duplicate prevention
- Referential integrity validation
- Source-to-target reconciliation
- Transaction management
- Credential management

### Phase 6 — Advanced Statistical Analysis

Performed descriptive statistics, segmentation, correlation analysis, hypothesis testing, feature engineering, and chronological dataset partitioning.

### Phase 7 — Predictive Machine Learning

Developed predictive models to estimate financial recovery outcomes.

The modeling workflow incorporated temporal validation, leakage prevention, comparative model evaluation, and model selection.

Tuned logistic regression was selected for recovery probability classification.

### Phase 8 — Decision Intelligence and Optimization

Translated predictive outputs into financially informed account prioritization.

Evaluated expected recovery value, operational expenses, analyst capacity, and alternative allocation strategies against a traditional FIFO baseline.

### Phase 9 — Business Intelligence and Reporting

Developed executive-level analytical reporting and visualizations covering financial performance, portfolio prioritization, operational efficiency, and workforce utilization.

### Phase 10 — Portfolio Deployment

Prepared public-facing analytical notebooks through output sanitization, credential screening, source preservation, documentation enhancement, and structural validation.

## Analytical Notebooks

| Notebook | Purpose |
|---|---|
| [RRIE_
