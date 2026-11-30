"""Pin the committed day-06 review sheet against the case data.

The sheet is the canonical blank sample for milestone 6 (the human
label review every provisional count waits on). Its provenance promise
- one row per gold label of real committed cases, control rows only for
empty-gold cases, every quote verbatim - was checked by hand on day 3
(docs/reviews/day-03-provenance.md) and nothing pinned it since.
"""
import json
from pathlib import Path

from medcode_audit.review import load_sheet

ROOT = Path(__file__).resolve().parents[1]
SHEET_PATH = ROOT / 'docs' / 'reviews' / 'day-06-label-review-sheet.json'


def _cases_by_id():
    cases = {}
    for path in (ROOT / 'data' / 'synthetic').glob('*.json'):
        case = json.loads(path.read_text())
        cases[case['id']] = case
    return cases


def test_committed_sample_sheet_validates():
    sheet = load_sheet(SHEET_PATH.read_text())
    assert sheet['rows'], 'the canonical sample sheet must have rows'


def test_sheet_rows_trace_to_committed_cases_verbatim():
    sheet = load_sheet(SHEET_PATH.read_text())
    cases = _cases_by_id()
    for row in sheet['rows']:
        case = cases.get(row['case_id'])
        assert case is not None, f'sheet row names an unknown case: {row}'
        if row['gold_code'] is None:
            assert case['gold_codes'] == [], (
                f'control row on a case with gold: {row["case_id"]}')
        else:
            gold = [(g['code'], g['evidence_quote'])
                    for g in case['gold_codes']]
            assert (row['gold_code'], row['evidence_quote']) in gold, (
                f'sheet row not in the case gold: {row}')
            assert row['evidence_quote'] in case['note_text'], (
                f'quote not verbatim in the note: {row["case_id"]}')


def test_canonical_sample_stays_blank_and_provisional():
    sheet = load_sheet(SHEET_PATH.read_text())
    assert sheet['provisional'] is True
    assert all(row['reviewer_mark'] is None for row in sheet['rows']), (
        'the canonical sample must stay unmarked; marks belong on a copy')
    assert all(row['reviewer_note'] == '' for row in sheet['rows'])
