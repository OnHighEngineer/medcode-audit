"""Pin hand-maintained doc references that drift silently.

The plans index is appended by hand every day, and the README carries
backticked repo paths a reviewer follows. The week-5 consistency read
caught a README reference to a file that did not exist (decision-log
2026-11-16); day 44 pinned the snapshot filenames. These tests pin the
remaining reference classes so a miss fails loudly instead of waiting
for the weekly read.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLANS = ROOT / 'docs' / 'plans'
PLANS_INDEX = (PLANS / 'README.md').read_text()
README = (ROOT / 'README.md').read_text()

# A backticked token that names a repo path: no spaces, ends in a file
# extension or a trailing slash (commands, flags and lane names never
# match this shape).
_PATH_TOKEN = re.compile(r'`([^`\s]+(?:\.md|\.json|\.html|/))`')


def test_every_day_plan_is_linked_in_the_plans_index():
    plans = sorted(p.name for p in PLANS.glob('20*.md'))
    assert plans, 'expected day plan files'
    for name in plans:
        assert f'({name})' in PLANS_INDEX, f'plan not linked in index: {name}'


def test_every_plans_index_link_resolves():
    links = re.findall(r'\((20[^)]+)\)', PLANS_INDEX)
    assert links, 'expected day plan links in the index'
    for name in links:
        assert (PLANS / name).is_file(), f'index links a missing plan: {name}'


def test_readme_backticked_repo_paths_exist():
    tokens = _PATH_TOKEN.findall(README)
    assert tokens, 'expected backticked repo paths in the README'
    for token in tokens:
        assert (ROOT / token).exists(), (
            f'README references a path that does not exist: {token}')
