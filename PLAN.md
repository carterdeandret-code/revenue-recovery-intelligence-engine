# Revenue Recovery Intelligence Engine: Performance Plan

## Goal

Reduce end-to-end execution time by 100x relative to a measured baseline while
preserving the five analytical notebooks, five dashboards, financial outputs,
model-validation safeguards, and allocation decisions. The 100x figure is a
target to test, not a measured or guaranteed result.

## Assumptions and constraints

- The measured workflow is the complete pipeline from synthetic data generation
  through reporting, not just notebook rendering or one model fit.
- The repository contains published notebooks and dashboards, but no runnable
  application package, test suite, dependency lockfile, sample database, or
  performance baseline. Database credentials and hosted services are not
  available here, so end-to-end timings cannot currently be reproduced.
- All published financial data and results are synthetic. Existing temporal
  validation, leakage prevention, financial reconciliation, analyst
  specialization, deadline, and capacity constraints are correctness
  requirements, not optimization candidates.
- Keep all five notebooks and dashboard files. Reduce duplicated work and
  implementation complexity rather than deleting analytical outcomes.
- The repository exposes prior remediation/QA steps in notebook code, but its
  available Git history does not establish a complete failure log. Treat those
  explicit integrity and reconciliation gates as known failure classes; do not
  claim every historical incident is represented.
- A faster result is acceptable only when the same fixed input snapshot and
  configuration produce equivalent assignments and financial totals.
- Processing minutes are strictly positive; analyst selection is ordered by
  computed assignment cost and then analyst ID. Processing time and hourly
  costs must be finite. These conditions are checked before allocation so
  cost-ordered search preserves the prior minimum-cost tie-break behavior.
- No downstream consumers are described beyond the notebooks, dashboards, and
  generated artifacts. Treat those as the visible contract; verify any
  unpublished consumers before removing or changing an integration layer.

## Measurement and acceptance

1. Capture per-phase and total wall-clock time (including database, storage,
   and network waits), row counts, hardware/runtime, dependency versions, and
   configuration on a fixed representative dataset.
2. Compare optimized and baseline runs under the same environment; report
   speedup as `baseline_seconds / optimized_seconds`. Do not claim 100x until
   the end-to-end ratio is measured.
3. Require exact account/analyst/date assignment parity for deterministic
   allocation changes, plus the existing financial and capacity assertions.
   Any intentional difference needs an explicit business decision first.
4. Track the following automatically on every comparable run: duplicate
   assignments, out-of-specialty assignments, deadline violations, capacity
   overruns, non-positive net recovery, count mismatches, and unreconciled
   financial totals.

## Known opportunities and safeguards

- Step 8.10 and the five-strategy benchmark contain separate copies of the
  capacity-constrained assignment search. Keep their selection rule aligned:
  earliest feasible date, then lowest computed assignment cost, then analyst
  ID. Continue through equal-cost candidates to preserve tie-breaks.
- The benchmark reruns the RRIE strategy even though Step 8.10 has already
  produced that allocation. Reuse and reconcile the existing result instead.
- Notebook 02 includes remediation and source-to-target integrity checks;
  notebooks 03–05 include data, model, allocation, and reporting QA gates.
  Preserve these checks when consolidating or accelerating phases.
- Do not remove MongoDB, PostgreSQL, Drive persistence, or any data lineage
  layer until a replacement has demonstrated equivalent provenance,
  idempotency, recovery, and published outputs on a reproducible fixture.

## Delivery sequence

1. **Done:** Search analysts in cost order, stop once costs exceed the best
   feasible candidate, and reuse the Step 8.10 RRIE allocation in the
   benchmark instead of recalculating it. Existing in-notebook QA gates remain
   in place.
2. Establish a reproducible baseline and a small fixed fixture that exercises
   allocation and financial reconciliation without hosted services.
3. Consolidate duplicated pipeline logic and reduce unnecessary data copies or
   remote round trips, preserving source-to-target checks and artifact formats.
4. Re-run correctness and performance comparisons after each change. Keep only
   changes that improve measured end-to-end runtime without changing required
   outputs; revisit the architecture if the measured result misses the target.
