# Session notes

Where things stand today: what works, what is in flight, what is
deliberately on hold. Decision rationale lives in `decision-log.md`;
the contract/spec trail in `docs/specs/`; the product story in
`flow.md`. Keep this short - today, blockers, next steps.

## Latest completed feature

### 2026-12-12: week-10 read - SESSION's "Works today" described features that never existed
Weekly read, with every reproducible claim re-run rather than assumed: the
README headline lines appear verbatim in a live demo run, upcoding is 17/17,
flow.md's day-4 counts reproduce exactly (25 missed / 35 unsupported / 16
negated applicable), all 25 spec numbers cited in flow.md resolve to files
(021 reserved, uncited), all 61 plans are linked from the index, and the
nine self-check lanes pass. The read also found the week's real problem:
SESSION's "Works today" listed a large surface this repo never had -
degraded-modes reporting, invariant lint, a golden-merge guard, a six-axis
rubric harness with a tuning loop, eval gates, an error taxonomy, a retry
policy, a lane-configurator, an eval CLI, per-lane `--limit`/`--base-url`
flags, "codes cached per case (042)" for a spec number that does not exist,
and a CI setup with concurrency and paths-ignore that ci.yml does not have.
Those words appear nowhere in src/, tests/ or the specs, and git log shows
them entering SESSION.md only in the day-48 rewrite. The section now lists
what the code actually ships, with the real spec numbers, and the on-hold
list drops its two unsupported items. 481 tests green on 3.10/3.11.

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

Guarantees: 481 tests green on Python 3.10.12 and 3.11; CI runs pytest on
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
- Day 61 (Dec 13): plan at `docs/plans/2026-12-13-day-61-plan.md` - small code
  only if a genuine gap appears; next weekly consistency read ~Dec 19.
- Then: milestone 6 review once access/process allows.
