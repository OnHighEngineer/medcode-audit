# Session notes

Where things stand today: what works, what is in flight, what is
deliberately on hold. Decision rationale lives in `decision-log.md`;
the contract/spec trail in `docs/specs/`; the product story in
`flow.md`. Keep this short - today, blockers, next steps.

## Latest completed feature

### 2026-12-14: mutation audit - the suite catches real breakage
Quiet docs day spent answering a reviewer's fair question: are the 481 tests
load-bearing or decorative? Twelve hand mutations across twelve modules, each
a single semantic change, every one turned the suite red - evidence accepted
any quote (52 failures), upcoding rank comparison flipped (6), review marks
swapped (3), PROVISIONAL banner dropped (11), deferred error type enabled
(31), runner marking everything caught (4), HTML escaping removed (3), lookup
defaulting instead of failing closed (2), token count off by one (16), the
synthetic-flag check disabled (5), the self-check always matching (1), and
the demo seed changed (14). Restoring each mutation returned 481 green. Also
checked and found sound: no test function lacks an assertion or a raises
check, `pip install -e .` works from a clean venv, and the installed package
runs demo and the self-check from outside the repo. No code shipped. 481
tests green on 3.10/3.11.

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
- Day 63 (Dec 15): plan at `docs/plans/2026-12-15-day-63-plan.md` - small code
  only if a genuine gap appears; next weekly consistency read ~Dec 19.
- Then: milestone 6 review once access/process allows.
