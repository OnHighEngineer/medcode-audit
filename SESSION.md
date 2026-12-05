# Session notes

Where things stand today: what works, what is in flight, what is
deliberately on hold. Decision rationale lives in `decision-log.md`;
the contract/spec trail in `docs/specs/`; the product story in
`flow.md`. Keep this short - today, blockers, next steps.

## Latest completed feature

### 2026-12-05: interview write-up counts fixed (395 -> 481 tests, 31 -> 53 days)
Docs day with a real fix. Sweeping the docs the earlier passes did not
cover turned up drift in docs/interview-writeup.md: its engineering-process
paragraph still said 395 tests and 31 days of consecutive commits, while
the repo has 481 tests and today is day 53. The write-up is a living doc
(it opens by saying every claim traces to decision-log.md, present tense,
no as-of date), so the stale numbers were a genuine reviewer-facing gap,
not a dated snapshot. Both counts updated; every other claim re-read and
still accurate. No code shipped. 481 tests green on 3.10/3.11.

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
  blank sheet's provenance is pinned; the review guide, the day-04
  review report and the spec-040 summary command stand ready).
- Coverage axis: v10 coverage UP on notes with real medications via the
  rubric-cue fix (029e). Coverage weight stays 1 until v10 n grows.
- Real-data sourcing and eval-on-branch stay manual; cost metrics,
  failure analysis and backlog creation stay manual.

## Next
- Day 54 (Dec 6): plan at `docs/plans/2026-12-06-day-54-plan.md` - small code
  only if a genuine gap appears; weekly consistency read ~Dec 7.
- Then: milestone 6 review once access/process allows.
