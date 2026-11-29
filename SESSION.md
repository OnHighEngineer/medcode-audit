# Session protocol (persistent memory across fresh sessions)

Each feature runs in a fresh session with no memory. The repo is the memory.

## Start of every session (in order, before touching code)
1. Read AGENTS.md (rules).
2. Read docs/plans/2026-10-13-30-day-plan.md and the latest docs/plans/*-day-NN-plan.md (what is next, what is done).
3. Read decision-log.md fully (what was chosen, why, what was rejected - do not re-propose rejected options without a new entry).
4. Read flow.md (current system and eval flow).
5. Read the relevant docs/specs/ file; run `pytest` to confirm the starting state is green.
6. State a one-paragraph summary of context and today's goal before starting.

## During the session
Spec first, failing tests next, then code. Never edit committed tests to make them pass.

## End of every session (required, before the final push)
1. Append decision-log.md entries (Chose / Why / Rejected) for every choice made.
2. Update flow.md to match the code.
3. Mark progress in the day plan and write the next day's plan file (docs/plans/YYYY-MM-DD-day-NN-plan.md) with open questions and handoff notes.
4. Run pytest, confirm green, commit as Manjunath S <manjuss0409@gmail.com>, push.

A session that skips the end steps leaves the next session blind. Treat it as not done.

## Latest completed feature: day 47 (2026-11-29)
Doc and plan reference pins (tests-only day). 478 passing tests (475
carried + 3 new, all frozen; no existing test touched) on Python
3.10.12 and 3.11.18. tests/test_docs_paths.py pins: every day plan
linked in the plans index, every index link resolving to an existing
plan, and every backticked repo path in the README existing. Each pin
was proven sensitive locally (an unlinked plan file or a corrupted
README path goes red, then green after restore); all three hold, so no
document or implementation changed. The procedure vocabulary branch
(items 23/24, spec 021 reserved) is ON HOLD awaiting an owner decision;
do not prep it.
Next: read the day-48 plan (week-8 consistency read).
