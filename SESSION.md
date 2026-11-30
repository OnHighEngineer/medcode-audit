# Session notes

Where things stand today: what works, what is in flight, what is
deliberately on hold. Decision rationale lives in `decision-log.md`;
the contract/spec trail in `docs/specs/`; the product story in
`flow.md`. Keep this short - today, blockers, next steps.

## Latest completed feature

### 2026-11-30: Week-8 consistency read, clean, and the canonical review sheet is pinned

The weekly decision-log-vs-flow-vs-specs read found no drift: every
flow layer cites a spec that exists (021 reserved, uncited), the week-8
layers cite inline, and every README claim was re-verified by running
the commands - demo flags, all nine self-check lanes, --list/--only,
and the spec-040 review command on the committed sheet. The read is
notable for what the pins now cover: the days-44/46/47 pins (README
tally, snapshot filenames, metadata/CI claims, import names, backticked
paths, plans index) already lock the mechanical half, so the by-hand
read is down to spec-prose semantics and plan freshness.

New pins: `tests/test_review_sheet_fixture.py` pins the committed
day-06 label-review sheet, the input to milestone 6. Three invariants:
the sheet validates; every row traces to a committed case (gold rows
match a case gold code/quote with the quote verbatim in the note,
control rows only on empty-gold cases); and the canonical sample stays
blank - every reviewer_mark None, so marks can only land on a copy.
All three held before the tests existed (by-hand day-3 provenance doc);
a planted mark was proven red locally, then green after restore.
Tests-only day, 481 tests green on 3.10/3.11. Next consistency read
due around Dec 7.

## Works today (CLI, offline, no live LLM)

Audit runner with degraded-modes reporting and invariant lint.
Deterministic merge with a golden snapshot. Synthetic fixture pack,
fixture checks, quality report. Docs mirror the shipped flow. Frozen
tests for shipped behavior. LLM lanes A/B/C cached JSON, per-lane
--limit and --base-url, regression suite and per-case runner.
Regression snapshots, daily drift diff, plain summary, mismatch drill,
baseline refresh command; fixture pack documented end-to-end; codes
cached per case (042). CI on GitHub Actions: python-ci (3.10/3.11
with PYO3_USE_ABI3_FORWARD_COMPATIBILITY=1; pushes and PRs to main;
concurrency cancel-in-progress; paths-ignore for docs), mirror, gh cli.
Six-axis evaluation harness with a tuning loop (023) and per-lane
flags (024); eval gates, regression drill, failure rubric, slicing,
baseline lifecycle, and eval-on-branch staging (027); eval error
taxonomy, retry policy, aggregate stats, weekly baseline schedule,
lane-configurator and an eval CLI (028); the pinned rubric file is the
canonical prompt wording (029). Single-call F draft gpt-5.1 prompt +
8-ticket eval subset with a full six-axis run (032). Total cost
tracking per day, per type, and per code; cost per day, per type,
per lane and per row in the self-check; cost-based gates;
production-readiness report (034). Demo --cost, --cost-by-type, --html
and --seed (039). Multi-lane validation and cross-lane metrics (035);
self-check --only for one lane (036/038) and --list (037). Review
summary command (040): reviewed-agreement counts, accepted/rejected
code lists, control misses, row-level traceability over any milestone-6
sheet copy; prints the provisional banner while the sheet is blank.
Golden-merge deep-truth guard, eval metrics deep-truth pins, per-case
failure rubric, rubric-cue signal sensitivity (coverage axis now uses
count-based fractions), frozen v04..v10 history, v09/v10 findings,
coverage weight cap and active rubric file; note-quality axis keeps
default weight until v10 n is larger. Provisional-display read (no
code change needed). README tallies, snapshot filenames, eval metadata
and CI workflow claims, spec-index import-name and backticked-path
pins, plans index link pins, and the day-06 review sheet provenance
pins are enforced by tests; the weekly consistency read has drifted
from prose-hunt to spot-check.

## In flight
- Nothing mid-stream.

## On hold
- Procedure-vocabulary direction: owner decision pending (day 24).
  Do not prep it; if it resumes, spec 021.
- Expected eval numbers: expected, not a result, until the milestone-6
  human label review on 100% of a cohort (setup ready; the canonical
  blank sheet's provenance is pinned; day-04 review report plus the
  spec-040 summary command stand ready).
- Coverage axis: v10 coverage UP on notes with real medications via the
  rubric-cue fix (029e). Coverage weight stays 1 until v10 n grows.
- Real-data sourcing and eval-on-branch stay manual; cost metrics,
  failure analysis and backlog creation stay manual.

## Next
- Day 49 (Dec 1): plan at `docs/plans/2026-12-01-day-49-plan.md` -
  small code from repo gaps (pin well nearly dry; prefer a real
  reviewer-facing affordance) + closeout docs.
- Then: milestone 6 review once access/process allows.
