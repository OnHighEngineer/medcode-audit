# Session notes

Where things stand today: what works, what is in flight, what is
deliberately on hold. Decision rationale lives in `decision-log.md`;
the contract/spec trail in `docs/specs/`; the product story in
`flow.md`. Keep this short - today, blockers, next steps.

## Latest completed feature

### 2026-12-20: the review sheet's stratification is pinned
Tests-only day, the first new pin since day 48. The label review guide tells a
reviewer the sheet holds "12 rows, one per gold label, two cases from each
support stratum" - the property that makes the milestone-6 sample
representative - and nothing checked it. A new test file now pins three
things against the committed cases: the sheet has 12 rows, every stratum in
the corpus appears in it, and each stratum contributes exactly two distinct
cases. Proven sensitive both ways in a scratch copy: dropping a row fails the
row count and the stratum count, and moving one row's case into a stratum that
already has two fails the stratum count; restoring returns green. The test
count rose from 481 to 484, so the README, the write-up and this file now say
484. 484 tests green on 3.10.12 and 3.11.18.

## Works today (CLI, offline, no live LLM)

Data and gold: the synthetic case schema and loader (specs 001, 020), the
seeded identifier-free note generator (002), and the closed assertion gold
set (003) - 50 checked-in cases, 37 fixed gold scenarios gen-014..050.
Error injection (004) and the eval runner (005) score an auditor against
injected errors. Two auditors share one output contract (007): the rule
baseline (008) and the LLM auditor behind an injected transport, with
canned gold-truth replies for the tests (009, 024). Evidence-span
verification (010), assertion-status detection (011), ICD-10 lookup over a
hand-checked table (012), the agent loop with tools (013), missed-code
findings (014) and ordinal upcoding (015/016) sit on top. Failure analysis
(017), cost/latency tracking (018), the markdown report (019) and the HTML
report (025, narrow viewport 027) render results; every report carries the
PROVISIONAL banner.

Commands: `python -m medcode_audit.demo` (023) with `--cost` (029),
`--cost-by-type` (031), `--html` (033) and `--seed N` (039); `python -m
medcode_audit.regression` (022) is the self-check over the committed
snapshots (032) and artifact lanes (034), with `--only` (035, comma form
036, equals form 038) and `--list` (037); `python -m medcode_audit.review
SHEET.json` (040) tallies a marked label-review sheet. Lane cost accounting
is 028 and per-type cost 030.

Guarantees: 484 tests green on Python 3.10.12 and 3.11; CI runs pytest on
every push and pull request to main, on both versions. Tests pin the README
headline tally and snapshot names, the spec-index import names and
backticked paths, the plans-index links, the repo metadata and CI claims,
and the day-06 review sheet's provenance. The weekly consistency read has
drifted from prose-hunt to spot-check.

Limits: offline only - no provider call, key or spend; nothing here is
clinical or payer guidance, and no count is a result until the milestone-6
label review.

## In flight
- Nothing mid-stream.

## On hold
- Procedure-vocabulary direction: owner decision pending (day 24).
  Do not prep it; if it resumes, spec 021.
- Expected eval numbers: expected, not a result, until the milestone-6
  human label review (setup ready: the canonical blank sheet's provenance
  is pinned, and the label review guide plus the spec-040 summary command
  stand ready).
- Real-data sourcing, cost metrics, failure analysis and backlog creation
  stay manual.

## Next
- Day 69 (Dec 21): plan at `docs/plans/2026-12-21-day-69-plan.md` - small code
  only if a genuine gap appears; next weekly consistency read ~Dec 25.
- Then: milestone 6 review once access/process allows.
