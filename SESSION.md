# Session notes

Where things stand today: what works, what is in flight, what is
deliberately on hold. Decision rationale lives in `decision-log.md`;
the contract/spec trail in `docs/specs/`; the product story in
`flow.md`. Keep this short - today, blockers, next steps.

## Latest completed feature

### 2026-12-13: prose-vs-code sweep clean; no LICENSE, flagged to the owner
Follow-up to the day-59/60 corrections, done mechanically instead of by eye:
every backticked flag and function call in README, flow.md, AGENTS.md,
SESSION.md, the interview write-up, all 41 specs and every review doc was
checked against the source - six real CLI flags, every referenced function
defined, and only three unknown tokens, each legitimate (a git `--format`
example in AGENTS.md, spec 039's rejected `--cases` non-goal, and the
injected `clock()` parameter in spec 018, which is real). A keyword scan for
feature words that would need code (cache, configurator, taxonomy, rubric,
golden, dashboard, endpoint, queue, scheduler, auth, parser) now hits only
this file's own correction narrative. flow.md's remaining counts (13 cases at
day 2, gen-004..013, syn-001..003, 37 gold, 50 total) reproduce, and
AGENTS.md's `.githooks` guard exists and enforces the co-author and identity
rules it states. One gap is real and is not the builder's to decide: the repo
has no LICENSE file, so it is all-rights-reserved by default - flagged to
main for the owner. 481 tests green on 3.10/3.11.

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
- Day 62 (Dec 14): plan at `docs/plans/2026-12-14-day-62-plan.md` - small code
  only if a genuine gap appears; next weekly consistency read ~Dec 19.
- Then: milestone 6 review once access/process allows.
