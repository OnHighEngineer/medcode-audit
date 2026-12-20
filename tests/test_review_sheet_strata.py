"""Pin the committed day-06 review sheet's stratification.

The label review guide (docs/reviews/label-review-guide.md) tells a reviewer
the sheet holds "12 rows, one per gold label, two cases from each support
stratum". That claim is what makes the sample representative of the corpus
for milestone 6, and until now nothing checked it: regenerating the sheet
with another size or seed could silently drop a stratum while the guide kept
promising coverage.

Strata are the note-marker groups from spec 006 (`stratum_key`): the letters
of the confirmed / negated / uncertain sentence markers a note carries, or
"none" when it carries none.
"""
import json
from pathlib import Path

from medcode_audit.review import load_sheet, stratum_key

ROOT = Path(__file__).resolve().parents[1]
SHEET_PATH = ROOT / 'docs' / 'reviews' / 'day-06-label-review-sheet.json'
CASES_PER_STRATUM = 2
SHEET_ROWS = 12


def _notes_by_id():
    notes = {}
    for path in (ROOT / 'data' / 'synthetic').glob('*.json'):
        case = json.loads(path.read_text())
        notes[case['id']] = case['note_text']
    return notes


def _sheet_strata():
    """Return {stratum: [case ids]} for the committed sheet."""
    sheet = load_sheet(SHEET_PATH.read_text())
    notes = _notes_by_id()
    strata = {}
    for row in sheet['rows']:
        case_id = row['case_id']
        assert case_id in notes, f'sheet row names an unknown case: {case_id}'
        key = stratum_key({'note_text': notes[case_id]})
        strata.setdefault(key, [])
        if case_id not in strata[key]:
            strata[key].append(case_id)
    return strata


def test_sheet_has_the_documented_row_count():
    sheet = load_sheet(SHEET_PATH.read_text())
    assert len(sheet['rows']) == SHEET_ROWS


def test_every_corpus_stratum_is_represented_in_the_sheet():
    notes = _notes_by_id()
    corpus = {stratum_key({'note_text': note}) for note in notes.values()}
    assert corpus, 'expected committed cases'
    assert set(_sheet_strata()) == corpus


def test_each_stratum_contributes_two_distinct_cases():
    strata = _sheet_strata()
    for key, case_ids in sorted(strata.items()):
        assert len(case_ids) == CASES_PER_STRATUM, (
            f'stratum {key!r} contributes {len(case_ids)} cases, '
            f'expected {CASES_PER_STRATUM}: {case_ids}')
