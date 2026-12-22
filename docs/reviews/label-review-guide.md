# Label review guide (milestone 6)

Short version: copy the sheet, judge each row of the copy against its note,
mark agree or disagree in the copy. Until this review is recorded, every eval
number stays provisional.

## What to open
- The sheet: `docs/reviews/day-06-label-review-sheet.json` (12 rows, one per gold
  label, two cases from each support stratum). This committed file is the
  canonical sample and stays blank: tests pin every reviewer_mark to null
  (day 48), so never mark it in place.
- Your working copy: run
  `cp docs/reviews/day-06-label-review-sheet.json docs/reviews/<your-name>-label-review.json`
  and mark the copy.
- The notes: `data/synthetic/<case_id>.json` holds the full note text for each
  `case_id` in the sheet.

## How to mark a row
For each row, read the case note and compare `gold_code` and `evidence_quote`:
- `agree`: the quote is verbatim in the note and clinically supports the code.
- `disagree`: anything is off (wrong code, quote does not support it, quote not
  verbatim). Write what is wrong in `reviewer_note`.
- Rows with `gold_code: null` are empty-gold controls: mark `agree` if no code is
  supported by the note, `disagree` if one should be there.

Leave `reviewer_mark` null for rows you skip. Do not edit `gold_code` or
`evidence_quote` in the sheet; the sheet is a record, not a fixture.

## After marking
Get the counts and the disagreement list (day 45, spec 040):
```
PYTHONPATH=src python -m medcode_audit.review docs/reviews/<your-name>-label-review.json
```
The command validates the sheet, prints the provisional counts and one line per
disagreement; unreviewed rows are reported, not an error. The same tally is
available as a library call (`summarize_review`) for anyone scripting it.

## What happens to disagreements
Disagreements stay in the sheet as evidence. A fixture changes only through a
logged decision-log entry (what changed, why, which sheet rows motivated it).
The sheet is the evidence; the decision log is the authority.

## Extending the sample
The sample is deterministic: `sample_cases(all_cases, size, seed)`. The checked-in
sheet used `size=12, seed=42`. A larger sample (or a second seed) is a new sheet;
regenerate, never hand-pick cases.

A replacement sheet needs its own pins. `tests/test_review_sheet_strata.py`
asserts the committed sheet has 12 rows and two distinct cases from each
support stratum, so if you swap in a sheet of a different size or shape, update
that test's `SHEET_ROWS` and `CASES_PER_STRATUM` constants in the same change.
Otherwise CI fails on a deliberate edit and reads like drift.
