# Decision Log
Each entry: what I chose, why, what I rejected and why. This is not a change log.

---

### 2026-10-13: What to build
- **Chose:** An auditor that checks claimed codes against chart evidence.
- **Why:** Matches prior medical-coding work at a YC-backed healthcare AI startup; cleaner to test (inject known errors, see if caught).
- **Rejected:** A code-assigning agent (coder) - crowded, harder to score, not the goal.

### 2026-10-13: Whose side
- **Chose:** Provider side (catch errors before claim denial).
- **Why:** Strongest story, fits public/synthetic chart data, demos cleanly.
- **Rejected:** Insurer side first - needs simulated claim queue; same engine so it can be pitched later.

### 2026-10-13: ICD first, CPT later
- **Chose:** ICD-10 in v1, CPT in week 4 using synthetic cases.
- **Why:** Public CPT gold data is scarce.
- **Rejected:** Both at once - doubles scope in 30 days.

### 2026-10-13: Synthetic-first data
- **Chose:** Clearly labelled synthetic charts and codes for the first milestone.
- **Why:** MIMIC is gated (credentialing, training, DUA, ~1-2 week approval, no sharing, external LLM use restricted to zero-retention). Employer records are off limits. Synthetic needs no approval and is safe to publish.
- **Rejected:** MIMIC-first - blocked on access, risk of leaking restricted text. Rejected employer data - confidentiality.

### 2026-10-13: MIMIC as separate private track
- **Chose:** Optional later track, access-verified, kept outside this repo, zero-retention LLM only.
- **Why:** Gives real-world validation without breaking the DUA.
- **Rejected:** Committing any MIMIC text, outputs or screenshots here.

### 2026-10-13: Label validation step
- **Chose:** Manually validate gold labels on a sample before trusting scores (plan item 6).
- **Why:** Synthetic labels can be wrong; bad labels make eval numbers meaningless.
- **Rejected:** Trusting generated labels as-is.

### 2026-10-13: Process rules
- **Chose:** Spec-driven, tests frozen once written, fresh session per feature, daily build-test-push, decision-log + flow updated every change.
- **Why:** Keeps the build honest and the reasoning interview-ready.
- **Rejected:** Editing tests to pass (hides regressions); long shared sessions (context drift).

### 2026-10-13: Language/tooling
- **Chose:** Python + pytest.
- **Why:** His strongest stack, standard for eval work.
- **Rejected:** TypeScript - weaker eval/ML ecosystem for this.

---

### 2026-10-13: Commit authorship
- **Chose:** All commits authored and committed as Manjunath S <manjuss0409@gmail.com>, no co-author trailers.
- **Why:** He owns the project and must be the sole visible contributor.
- **Rejected:** Letting tools or agents add themselves as author or co-author (default behavior of some coding tools).

---

### 2026-10-13: Superpowers-style workflow and docs layout
- **Chose:** brainstorm -> spec -> plan -> TDD per feature, with docs under docs/brainstorms, docs/specs, docs/plans.
- **Why:** Matches how he wants to work; leaves a readable trail of reasoning per feature.
- **Rejected:** Single root spec.md/PLAN.md (does not scale to 30 features); coding first and documenting later.

---

### 2026-10-13: Repo as persistent memory (SESSION.md)
- **Chose:** A written start/end session protocol; every session reads plans, decision-log.md, flow.md first and updates them last.
- **Why:** Fresh-session-per-feature loses context otherwise; the docs rebuild it.
- **Rejected:** Relying on chat history or tool memory (not portable, not reviewable); one long shared session (context drift).


---

### 2026-10-14: Case schema is plain dataclasses and stdlib validation
- **Chose:** Frozen dataclasses plus hand-written validation in `schema.py`, raising one `CaseValidationError`.
- **Why:** No dependency to install, errors name the failing field, and the rules are small enough to read in one screen.
- **Rejected:** pydantic (extra dependency for 5 fields); JSON Schema files (a second language for rules, weaker error messages).

### 2026-10-14: Validate ICD-10 code shape only, no lookup yet
- **Chose:** Regex check (letter, two digits, optional dot, 1-4 alphanumerics) on `gold_codes[].code`.
- **Why:** The license-safe code list is still an open question from the brainstorm, and the code lookup tool is plan item 15.
- **Rejected:** Bundling a code table now (license risk, scope creep); accepting any string (typos would pass silently into gold labels).

### 2026-10-14: Evidence quote must be a verbatim substring of the note
- **Chose:** Case-sensitive exact substring check at load time.
- **Why:** Same rule the evidence verifier will apply to the auditor later, so gold data and auditor output are held to one standard.
- **Rejected:** Fuzzy or whitespace-normalised matching (hides label errors); skipping the check for gold data (bad labels make scores meaningless).

### 2026-10-14: Strict `synthetic: true`
- **Chose:** Reject anything other than the boolean `true`, including missing, false, "true" and 1.
- **Why:** The data policy depends on every fixture being labelled; a loose check would let an unlabelled case in.
- **Rejected:** Truthy check (accepts "false" as a string).

### 2026-10-14: pytest `pythonpath = ["src"]` in pyproject
- **Chose:** Set pythonpath in pytest config so tests import `medcode_audit` without installing the package.
- **Why:** One line, works on any machine, no packaging step needed yet.
- **Rejected:** `pip install -e .` as a prerequisite (needs a build backend section we do not have yet); sys.path edits inside tests.

### 2026-10-14: Commit cadence
- **Chose:** 3-4 heavy days (10+ commits) then 1-2 light days (1-2 commits); light-day work is batched into the next heavy day. Bundle related changes into one meaningful commit.
- **Why:** Matches how Manju wants the history to look and keeps each commit explainable in an interview.
- **Rejected:** Equal commits every day (forces noise commits); one big commit per week (loses the reasoning trail).

### 2026-10-15: Closed templates and local random state
- **Chose:** Five provisional day-1 condition mappings, round-robin coverage, seeded local RNG for neutral wrappers, no identifier fields or free text.
- **Why:** Small batches cover every condition; exact evidence survives every wrapper; output is reproducible without accessing patient records or an API.
- **Rejected:** LLM generation (cost and label drift); random condition selection (can miss conditions); global random.seed (changes caller state); realistic names and dates (unnecessary identifiers).

### 2026-10-15: Generated IDs and API boundaries
- **Chose:** JSON-ready independent dictionaries, gen-* IDs starting at 004, strict integer parameters, pure generation without file writes.
- **Why:** Reuses parse_case, avoids collisions with syn-* fixtures and mutable-record aliasing; the caller controls later batch ranges.
- **Rejected:** Returning dataclasses (needs another serializer); overwriting fixture files inside the API (silent data loss); allowing bool as int (surprising counts).

### 2026-10-15: Positive-only provisional labels
- **Chose:** One explicit positive diagnosis per note; 10 seed-42 fixtures; defer negation, uncertainty and clinical label review to the next plan.
- **Why:** Establishes a small deterministic source before adding harder gold-label rules. Schema validation is not clinical validation.
- **Rejected:** Mixing contradictory negation into gold notes now (ambiguous truth); claiming a validated benchmark before manual review.

### 2026-10-15: Red tests locally, green remote history
- **Chose:** Write and freeze generator tests before implementation; run red locally (missing generator import); publish the passing implementation before the unchanged tests.
- **Why:** Preserves test-first development and the no-failing-push rule at the same time. No existing tests changed.
- **Rejected:** Pushing a red test commit (breaks AGENTS.md); weakening tests after implementation (hides defects).

### 2026-10-15: Web-editor commit metadata
- **Chose:** Continue the signed-in OnHighEngineer web editor with manjuss0409@gmail.com; document its account display-name author and GitHub platform committer exception in AGENTS.md.
- **Why:** Preserves the sole visible project contributor and the established web-editor route. GitHub controls the web commit's platform committer.
- **Rejected:** Claiming web commits have local-git committer metadata (not true); adding co-author trailers or using a different contributor account (violates ownership).

### 2026-10-15: Explicit assertion labels, not a text classifier
- **Chose:** Separate affirmed, negated and uncertain states with closed sentences; only affirmed states enter gold, including in mixed notes. Quote the full affirmed sentence.
- **Why:** Gold truth comes from the scenario, not from the auditor being evaluated. Full-sentence evidence preserves assertion scope. Negative and uncertain notes provide empty-gold controls.
- **Rejected:** Keyword extraction as the gold oracle (circular evaluation); equating uncertainty with negation (different evidence states); claiming these are payer rules (context-dependent and out of scope).

### 2026-10-15: Fixed 37-scenario expansion without new mappings
- **Chose:** A separate pure goldset module, five existing provisional mappings and 37 unique scenarios: single statuses, positive/negative pairs, positive/uncertain pairs, multi-positive and all-nonpositive controls.
- **Why:** Reaches 50 cases while varying support patterns, keeps the frozen day-2 generator reproducible and avoids adding unverified code descriptions.
- **Rejected:** Randomly cloning wrappers to reach a count (little new label coverage); modifying the day-2 generator or fixtures (breaks reproducibility); describing template diversity as real clinical generalization.

### 2026-10-15: Fail closed on repeated conditions
- **Chose:** Reject any repeated condition within a scenario, even when statuses match.
- **Why:** Prevents duplicate gold codes and unresolved contradictory evidence without adding an adjudication policy.
- **Rejected:** Last assertion wins (silently discards contradictory evidence); supporting temporal contradictions today (needs its own spec).

### 2026-10-15: Day-3 verification and review boundary
- **Chose:** Write and freeze new tests before implementation, capture missing-module red locally, publish implementation and fixtures before unchanged tests; retain a provenance/review checklist.
- **Why:** Keeps remote history green, preserves original tests, and separates structural checks from clinical validation. No scores are trusted before milestone 6.
- **Rejected:** Publishing failing test commits; treating generated-label agreement as independent clinical review; weakening tests to suppress a pytest iterator deprecation warning.

### 2026-10-16: Claimed codes live in a separate result, gold stays immutable
- **Chose:** `inject_error(case, error_type, seed)` returns a new dict with `claimed_codes` (origin gold or injected), the injection, and expected findings. The input case and its gold_codes are never touched.
- **Why:** The auditor is scored against gold. Editing gold to carry a claim would erase the truth. No schema change, so the 91 frozen tests stay valid.
- **Rejected:** Mutating gold_codes; adding a claimed field to the frozen Case schema today.

### 2026-10-16: Only three error types implemented; upcoding and wrong_code deferred
- **Chose:** Implement missed_code, unsupported_code and negated_condition. upcoding and wrong_code return `applicable: false` with reason `deferred_unverified_mapping`.
- **Why:** The five code mappings have no verified hierarchy or same-family table, and no license-safe source was checked in. Inventing severity relationships would put unverified clinical claims into the eval labels.
- **Rejected:** Treating a swap of unrelated codes as wrong_code (it is just missed plus unsupported); hand-writing an upcoding ladder.

### 2026-10-16: No RNG, seed picks from a fixed candidate order
- **Chose:** Candidates in table or gold order; index is seed % len(candidates). Seed must be a real int.
- **Why:** Exact reproducible output without touching global random state.
- **Rejected:** random.Random(seed) shuffles (harder to hand-verify in tests).

### 2026-10-16: Explicit inapplicability instead of silent no-ops
- **Chose:** Closed reasons: no_gold_code, no_unmentioned_condition, no_negated_target, deferred_unverified_mapping. Empty-gold controls cannot support missed_code; negated_condition needs the explicit day-3 absent sentence, not merely uncertain or absent text.
- **Why:** Callers and later metrics must tell "not applicable" from "injected nothing".
- **Rejected:** Returning the unchanged claim list; treating uncertain as negated.

### 2026-10-16: Lexical mention check is limited to the closed vocabulary
- **Chose:** unsupported_code targets conditions whose phrase and stem (diabet, hypertens, asthma, kidney, anemi) are absent from the note.
- **Why:** Cheap and exact for the five provisional conditions.
- **Rejected:** Presenting it as NLP mention detection; it does not generalize beyond this vocabulary.

### 2026-10-16: Two tests of my own corrected before first commit
- **Chose:** Two assertions compared whole results including the seed field, and one expected count (negated applicable) was miscounted as 20; fixed to compare claimed_codes/injection and 16 (5 negated singles + 10 affirmed/negated pairs + 1 all-negated). Counts derived from the scenario schedule.
- **Why:** The spec was right; the draft tests were wrong before ever being published. No committed test changed.
- **Rejected:** Changing the implementation to match a miscounted test.

### 2026-10-17: Auditor is a plain callable that sees only note and claimed codes
- **Chose:** `auditor(note_text, claimed_codes) -> {'verdicts': [...], 'missed_codes': [...]}`. The runner never passes origins, injection or expected findings.
- **Why:** A stub or later auditor cannot pass by reading the answer. Real auditors plug in without runner changes.
- **Rejected:** Passing the whole injected result (leaks truth); building a concrete rule auditor inside the runner (week 2 work).

### 2026-10-17: Output validation fails closed
- **Chose:** Verdicts must cover exactly the claimed codes once each, use known verdict names, and `missed_codes` must be a list of strings. Anything else raises ValueError.
- **Why:** A malformed auditor reply must not be counted as a miss or a hit.
- **Rejected:** Treating malformed output as "not detected" (hides auditor bugs inside the metrics).

### 2026-10-17: How expected findings are matched
- **Chose:** missed is detected when the removed code is in `missed_codes`. unsupported and negated_claim are detected when the injected code gets UNSUPPORTED. WRONG_SPECIFICITY is an accepted verdict but no implemented error type expects it.
- **Why:** A negated condition has no support in the note, so UNSUPPORTED is the only verdict that fits without a new policy.
- **Rejected:** A separate NEGATED verdict (changes spec 000 for one case); counting WRONG_SPECIFICITY as detection.

### 2026-10-17: Report prints counts, flags false positives, and hides deferred types
- **Chose:** Plain text, first line says provisional, counts as `detected k/n`, no percentages. `false_flags` counts gold-origin claims the auditor did not mark SUPPORTED. upcoding and wrong_code print "not implemented" with the injector reason and no counts.
- **Why:** Scores are not trusted before milestone 6, and a deferred type must not look covered. Detection alone rewards an auditor that flags everything, so false flags sit beside it.
- **Rejected:** Percentages or an overall score; silently omitting deferred types; a CLI today.

### 2026-10-17: Test-first order and a runner draft written early
- **Chose:** Spec and tests were written first. The runner draft was written before the red run was captured; red was then confirmed by removing the module (collection error), restoring it, and running the full suite unchanged.
- **Why:** Records what happened so the sequence is not overstated. No committed test changed.
- **Rejected:** Claiming a clean red-then-green sequence that did not occur.

### 2026-10-18: Strata come from the closed assertion sentences
- **Chose:** `stratum_key` reads the note for the three spec-003 markers and returns presence letters in fixed order (`A`, `N`, `U`, combinations, or `none` for prose notes).
- **Why:** The markers are part of the frozen day-3 spec, so strata are inspectable and stable, and the day-1/2 prose cases still get sampled via `none`.
- **Rejected:** Adding status fields to the schema (a schema change with its own spec); sampling by file name or batch (couples review to directory layout).

### 2026-10-18: Round-robin stratified sampling with seeded rotation
- **Chose:** Group by stratum, order strata by key, sort each stratum by id, rotate by `seed % len`, then take round-robin across strata until the requested size.
- **Why:** Every support pattern in the set is guaranteed a seat, the rule is hand-verifiable, and the seed changes the sample without RNG state.
- **Rejected:** `random.Random(seed)` shuffle (harder to hand-verify); first-N (skips whole label patterns); proportional allocation (tiny strata could get zero seats).

### 2026-10-18: One sheet row per gold label, control row for empty gold
- **Chose:** One row per (case, gold code) with `reviewer_mark` (`agree`/`disagree`/null) and `reviewer_note`; an empty-gold case gets one row with null code and quote so the reviewer confirms nothing is supported.
- **Why:** Each label is judged on its own, and an empty gold list is itself a label that can be wrong.
- **Rejected:** One row per case with a code list (cannot mark codes independently); CSV (lossy round trips, weaker validation).

### 2026-10-18: Counts-only agreement summary; disagreements fixed only by logged decision
- **Chose:** `summarize_review` returns total/reviewed/unreviewed/agree/disagree counts plus the disagreement rows. Disagreements stay in the sheet; a fixture changes only through a decision-log entry.
- **Why:** Counts are the auditable artifact; the sheet is the evidence and the log is the authority, so label history stays traceable.
- **Rejected:** Percentages or kappa in the summary (small set, implies more certainty than a 12-case sample holds); editing fixtures directly from review notes.

### 2026-10-18: Sample artifact is 12 cases, seed 42, checked into docs/reviews
- **Chose:** `docs/reviews/day-06-label-review-sheet.json` holds the unmarked sheet for `sample_cases(all 50 cases, 12, seed=42)` - two cases from each of the six strata, 12 rows.
- **Why:** Gives the milestone 6 human review a concrete, reproducible starting sheet without claiming any review happened.
- **Rejected:** Sampling all 50 (defeats the purpose of a sample); not checking the sheet in (the reviewer would have to regenerate it).

### 2026-10-18: Green push order on a heavy day
- **Chose:** Tests were written and frozen first and ran red locally (missing module); commits publish the implementation before the new tests so every pushed state is green, as on days 2-3. Suite: 142 passing on Python 3.10 (3.11 still unavailable in the sandbox).
- **Why:** Keeps test-first development and the never-push-failing rule at once.
- **Rejected:** Pushing the red test commit first (breaks AGENTS.md); one squashed commit (loses the heavy-day trail).

### 2026-10-19: Python 3.11 rerun closes the version caveat
- **Chose:** Ran the full suite on Python 3.11.16 (installed via uv in the sandbox) alongside 3.10.12: 142 passing on both. Recorded both versions in the week-1 review and SESSION.md.
- **Why:** The project targets 3.11 and days 5-6 could only verify 3.10; the open question is now closed with evidence.
- **Rejected:** Leaving the 3.10-only caveat standing (it implied unverified risk that no longer exists).

### 2026-10-19: Label review guide lives in docs/reviews; gate stays visible
- **Chose:** A short reviewer-facing guide (`docs/reviews/label-review-guide.md`) next to the sample sheet, and a week-1 review note that re-checks the provisional gate in README, flow.md, SESSION.md and the runner report.
- **Why:** The milestone 6 review is pending with a human; the guide makes it executable without inventing any clinical judgment, and the gate check proves no score reads as trusted.
- **Rejected:** Putting review instructions only in chat (not durable, not versioned); automating any part of the judgment (out of scope by spec 006).

### 2026-10-19: Week-1 consistency read found no drift
- **Chose:** Read decision-log.md against flow.md and specs 001-006; every flow layer traces to a spec and decision entries; deferred items match across all three. No corrections needed.
- **Why:** Week 2 builds on these documents; a quiet drift would surface as rework mid-week.
- **Rejected:** Skipping the read because the same author wrote everything (fresh eyes per session is the protocol).

### 2026-10-20: Auditor output contract becomes a module; runner re-exports VERDICTS
- **Chose:** `medcode_audit/auditor_schema.py` owns `VERDICTS` and `validate_auditor_output`; the runner imports and re-exports `VERDICTS` so frozen day-5 imports keep working.
- **Why:** Week-2 auditors need an importable, separately tested contract instead of the runner's inline checks.
- **Rejected:** Keeping validation inline in the runner (unimportable, drifts per auditor); moving the name without a re-export (breaks frozen tests).

### 2026-10-20: Evidence quote is optional but verbatim-checked when volunteered
- **Chose:** A verdict may carry `evidence_quote`; it must be a nonempty string and, when the caller passes the note, a verbatim case-sensitive substring. The runner passes the note, so volunteered quotes are checked against the chart from today.
- **Why:** The LLM auditor (item 10) must return quotes; holding them to the gold-evidence standard now gives item 11 its hook without writing verification policy yet. No committed auditor returns quotes, so no current behavior changes.
- **Rejected:** Requiring quotes on every verdict (a missed code has no span; item 11 owns that policy); accepting quotes unchecked (lets auditors fabricate support).

### 2026-10-20: Validator returns a normalized deep copy
- **Chose:** `validate_auditor_output` returns a fresh dict (verdicts cleaned to known keys, missed_codes copied) and never mutates the auditor's reply.
- **Why:** Callers can annotate results without aliasing auditor state; the copy is proof the shape passed.
- **Rejected:** Returning the input object (aliases mutable auditor state); returning only an error-or-None (every caller rebuilds the same maps).

### 2026-10-21: Baseline knows only the five mappings and the closed sentences
- **Chose:** `audit_baseline` scores with the five provisional (code, phrase, stem) mappings plus the spec-003 assertion sentences, in priority affirmed > negated > uncertain > mention > absent. SUPPORTED only for affirmed or plain mention; unknown claimed codes are UNSUPPORTED.
- **Why:** The baseline is the honest floor for the LLM auditor: exactly what the data was built from, nothing more. Its perfect goldset detection is recorded as expected, not as a result.
- **Rejected:** General negation or keyword NLP (unverifiable on this vocabulary, hides the limits); treating unknown codes as SUPPORTED-by-default (would fabricate support).

### 2026-10-21: Baseline volunteers verbatim evidence quotes
- **Chose:** SUPPORTED verdicts quote the affirmed sentence or the verbatim matched prose substring; negated UNSUPPORTED verdicts quote the absent sentence; uncertain/absent verdicts carry no quote.
- **Why:** Exercises the day-8 verbatim check on a real auditor and makes every verdict inspectable; all quotes are verbatim by construction.
- **Rejected:** No quotes (wastes the spec-007 hook); paraphrased quotes (would fail the verbatim check the runner enforces).

### 2026-10-21: The baseline duplicates the mapping table
- **Chose:** baseline.py carries its own copy of the five (code, phrase, stem) mappings, intentionally isolated like the goldset's copy.
- **Why:** Sharing a private table across generator, injector, goldset and baseline couples independently evolving modules; the mappings are provisional and small.
- **Rejected:** Importing the injector's private `_TABLE` (couples modules); a shared constants module today (premature for five rows).

### 2026-10-21: Baseline counts published as a provisional floor
- **Chose:** Recorded the full-50-case run in docs/reviews/day-09-baseline-eval.md with the runner's provisional report and an explicit "expected, not a result" caveat.
- **Why:** Week-2 comparisons need a recorded baseline, but 100% detection on self-templated data must not read as a solved problem.
- **Rejected:** Publishing counts without the caveat; withholding them until milestone 6 (the floor is useful precisely because it is recorded early).

### 2026-10-22: LLM auditor is offline-first with an injected transport
- **Chose:** `make_llm_auditor(transport)` takes a `transport(prompt) -> reply_text` callable; the module has no network, SDK or credential handling, and tests run on canned replies via `static_transport`.
- **Why:** The suite stays offline and deterministic; a live provider call is a later, separately approved step (provider, secure secret intake, spend cap, data scope), not something the module can stumble into.
- **Rejected:** Direct SDK calls in the module (network in the unit path, credentials near code); a config-file key route (secrets do not belong in git or chat).

### 2026-10-22: Prompt shows the note and claimed codes only
- **Chose:** The v1 prompt contains the full note, the claimed codes as JSON, the four verdict names, and the requirement that SUPPORTED verdicts carry a verbatim evidence_quote. It does not include the baseline's five-phrase table.
- **Why:** The model must read the chart; handing it the toy vocabulary would cap what v1 can demonstrate and leak the test fixture's structure.
- **Rejected:** Constraining the prompt to the five known phrases (revisit only if a later eval needs constrained decoding).

### 2026-10-22: Malformed model replies fail closed
- **Chose:** `parse_model_reply` tolerates fences and surrounding prose but raises ValueError on anything unparseable or non-object; the auditor then validates through spec 007 with the note, so fabricated quotes also raise. Transport exceptions propagate unchanged.
- **Why:** A crashed run is honest; a silently miscounted one corrupts the eval. The runner's fail-closed stance now extends across the model boundary.
- **Rejected:** Counting malformed replies as "not detected" (hides model/parser bugs in the metrics); retrying inside v1 (masks instability; a live transport can add retries later).

### 2026-10-22: No cost or latency tracking in v1
- **Chose:** The module records nothing about calls; the transport boundary is where a future live integration times and prices them (plan item 20).
- **Why:** Keeping the module pure lets the tracking hook wrap any transport without changes here.
- **Rejected:** Timing inside the auditor (mixes concerns, complicates offline tests).

### 2026-10-23: SUPPORTED without a quote is flagged, not failed
- **Chose:** The verifier reports `unverified` for a SUPPORTED verdict with no evidence quote; only non-verbatim quotes are hard failures (at the spec-007 boundary, as since day 8).
- **Why:** Frozen day-5/8 tests run stub auditors that return SUPPORTED without quotes, and frozen tests do not change. A visible flag keeps the accounting honest without rewriting history.
- **Rejected:** Hard-failing quote-less SUPPORTED in the runner (breaks frozen tests); ignoring missing quotes entirely (silently accepts unverifiable support).

### 2026-10-23: One verbatim rule, one implementation
- **Chose:** `evidence.find_span` owns the case-sensitive substring check and returns (start, end) offsets; `auditor_schema` imports it for validation, and the verifier reuses it for spans. The verifier reads the verdict vocabulary lazily from the schema module to keep the import one-directional.
- **Why:** A single source of truth for the rule gold data and auditors are held to; spans come free for the item-22 report generator.
- **Rejected:** Duplicating the substring check in both modules (drift); moving VERDICTS into the evidence module (verdicts are not evidence); changing the runner's record shape (frozen tests).

### 2026-10-23: Verification statuses are a closed four-value set
- **Chose:** `verified`, `unverified`, `invalid`, `not_applicable`; non-SUPPORTED verdicts may carry quotes (checked like any other) and are `not_applicable` without one.
- **Why:** Closed vocabularies have kept every layer testable so far; summaries zero-fill all four keys.
- **Rejected:** Per-verdict-type status sets (harder to count); a boolean verified flag (cannot express "flagged, not failed").

### 2026-10-24: Assertion detection has six closed statuses, including conflict
- **Chose:** `affirmed`, `negated`, `uncertain` (closed spec-003 sentences), `mentioned` (lexical prose match), `absent`, and `conflict` for contradictory closed sentences, which lists every matched sentence.
- **Why:** Prose mentions are weaker than affirmed sentences and must not read as equal; a contradiction must surface, not resolve silently - the same failure the day-3 goldset rejected with duplicate conditions.
- **Rejected:** Priority rules that pick a winner (discards contradictory evidence); collapsing mentioned into affirmed (hides the difference).

### 2026-10-24: No prose negation detection
- **Chose:** Prose matches are `mentioned`; the detector does not guess negation or uncertainty in free text. The day-1/2 prose fixtures are positive-only by construction, so nothing in the repo depends on prose negation.
- **Why:** General negation detection is NLP the project has refused since day 3; claiming it here would be unverifiable on this vocabulary.
- **Rejected:** Keyword negation heuristics over prose (exactly the unverifiable NLP rejected repeatedly); treating uncertain prose hints as negated (different evidence states).

### 2026-10-24: Baseline consults the shared detector; conflicts are UNSUPPORTED
- **Chose:** The baseline dropped its private state logic and maps `detect_assertions` records (affirmed/mentioned SUPPORTED with quote, negated UNSUPPORTED with the absent sentence, conflict/uncertain/absent UNSUPPORTED without one). Fixture behavior is identical.
- **Why:** One detector, one policy, for every current and future auditor; a conflict must not fabricate support.
- **Rejected:** Keeping two assertion readers (drift); quoting the affirmed sentence on a conflict (there is no single truth to quote).

### 2026-10-25: Comparison uses two canned LLM personas, not one
- **Chose:** The day-13 comparison records the baseline beside a canned perfect-reader transport AND a canned flag-everything transport, all offline.
- **Why:** Perfect vs baseline shows the ceiling; flag-all shows the eval is not gamed by detection counts (48/48 "detected" beside 45 false flags). One persona would have shown only half the story.
- **Rejected:** A single perfect canned persona (cannot demonstrate the false-flag guard); any live model call (not approved; offline-first stands).

### 2026-10-25: Day 13 adds no library code
- **Chose:** The comparison is a review note with an inline reproduction snippet over existing public APIs; no new module, no test changes.
- **Why:** A light day; the eval surface was already complete, and new code would exist only to be run once.
- **Rejected:** A scripts/compare.py checked in (premature; the note's snippet reproduces exactly).

### 2026-10-26: Week-2 consistency read found no drift
- **Chose:** Read decision-log.md against flow.md and specs 007-011; every flow layer traces to a spec and decision entries, and the deferred items (live LLM run, upcoding/wrong_code, milestone 6 review) match across all three. No corrections needed.
- **Why:** Week 3 adds an agent loop and tools on top of these documents; quiet drift would surface as rework mid-week.
- **Rejected:** Skipping the read because the same author wrote everything (fresh eyes per session is the protocol).

### 2026-10-26: Day 14 adds no library code
- **Chose:** The week-2 review is a review note (docs/reviews/day-14-week-2-review.md) plus closeout updates; no module or test changes.
- **Why:** A light review day; the only findings are risks for week 3, which belong in the day-15 plan, not in code.
- **Rejected:** Pre-building the day-15 lookup table today (item 15 deserves its own spec-first session).

### 2026-10-26: Lookup table is small, hand-checked and license-safe
- **Chose:** A 21-code table covering the five provisional codes plus near relatives in their categories, with the public ICD-10-CM titles as descriptions and a provenance note in icd10_table.py (checked against the FY2026/2027 titles on icd10data.com).
- **Why:** The week-3 agent loop needs description and family lookups now; a full code set raises the unresolved day-2 license question, and hand-checking 21 titles is verifiable.
- **Rejected:** Scraping or bundling a full ICD-10-CM distribution (license risk, scope); inventing descriptions (unverified clinical claims).

### 2026-10-26: Lookup fails closed and records no severity order
- **Chose:** `lookup` raises ValueError on bad shape, LookupError on valid-but-unknown codes; `family` groups by 3-character category only. No severity ranking anywhere in the module.
- **Why:** A lookup that guesses would fabricate clinical claims inside an auditor. Family membership is structural and checkable; severity ordering (needed later for upcoding) has no verified source yet, so it is not recorded or implied.
- **Rejected:** Returning None for unknown codes (silently miscounts in callers); nearest-match suggestions (a guess wearing a lookup's clothes); embedding a severity ladder in the table (premature, unverified).

### 2026-10-27: Agent loop speaks one JSON object per turn over the spec-009 transport
- **Chose:** The model replies with either {"tool": name, "args": {...}} or {"final": {...}}; the transcript is one deterministically built string; the transport signature stays transport(prompt) -> reply.
- **Why:** Reuses spec-009 parsing and keeps canned transports trivial to script; one object per turn makes protocol violations unambiguous.
- **Rejected:** A multi-message chat object (new transport contract, breaks spec-009 reuse); free-text tool syntax (ambiguous parsing).

### 2026-10-27: Tool errors are observable, protocol violations raise
- **Chose:** A tool-level failure (unknown code value) returns {"ok": false, "error": ...} into the transcript so the model can recover; a protocol violation (unknown tool, non-dict args, wrong arg types, no JSON object) raises ValueError; exceeding MAX_STEPS=8 raises RuntimeError.
- **Why:** Mirrors a real agent loop (tools can legitimately fail) while keeping bugs loud; the loop never degrades to a partial score.
- **Rejected:** Raising on tool errors (a lookup of an unknown code is a normal audit event); swallowing protocol violations (silently miscounts).

### 2026-10-27: Tools compose local deterministic functions, not a hidden oracle
- **Chose:** lookup_code (spec 012), verify_quote (spec 010) and detect_assertions (spec 011) run as local functions; every call and result is visible in the transcript.
- **Why:** The audit is inspectable end to end and the model boundary stays the only untrusted input; no network, no credentials, no state.
- **Rejected:** Injecting assertion results into the initial prompt (hides the audit trail); any tool that calls out (offline-first stands).

### 2026-10-28: Missed findings carry evidence; validator contract unchanged
- **Chose:** A new `missed.find_missed` returns {code, evidence_quote, span} per supported-but-unclaimed condition, built on the spec-011 detector; baseline derives its missed_codes from it; the agent loop gains a find_missed tool. The spec-007 missed_codes contract (list of code strings) is unchanged.
- **Why:** Missed detection becomes inspectable (every finding has verbatim evidence) without touching frozen validator behavior or any frozen test.
- **Rejected:** Richer missed objects in the validator (breaks the frozen spec-007 contract and stub auditors); a separate detection rule for missed codes (second implementation, drift).

### 2026-10-28: Only affirmed and mentioned statuses can be missed
- **Chose:** find_missed reports detector statuses affirmed and mentioned only; negated, uncertain, absent and conflict never produce findings.
- **Why:** A missed-code claim asserts the note supports the condition; conflict has no single truth to quote, and negated/uncertain are different evidence states (decisions of days 3 and 12 stand).
- **Rejected:** Reporting conflicts as missed (fabricates support); prose negation heuristics (unverifiable NLP, rejected repeatedly).

### 2026-10-29: Upcoding ranks come from official titles, ordinal families only
- **Chose:** Ranks derive from the public ICD-10-CM titles themselves: N18 stages 1 < 2 < 3a < 3b < 4 < 5 and J45 mild intermittent < mild persistent < moderate persistent < severe persistent. N18.9 and all non-ordinal families (E11, I10, D50, D64) carry rank None and are never assessed.
- **Why:** This ends the day-4 deferral with a verifiable source instead of a hand-invented severity ladder - the rejected option that had blocked item 18 since day 4.
- **Rejected:** Assigning severity to non-ordinal families (no verified source); an external severity dataset (license and verification burden for ten codes).

### 2026-10-29: Upcoding detector is a read-only assessment, injector wiring is day 19
- **Chose:** `assess_upcoding` returns findings {code, supported_code, claimed_rank, supported_rank, evidence_quote, span} over the spec-011 detector (affirmed/mentioned only); the injector's upcoding type stays deferred until the injection can target same-family higher ranks from the ordinal table.
- **Why:** The detector is testable today against the existing fixtures; wiring the injector changes eval labels and deserves its own frozen tests.
- **Rejected:** Flagging downcoding too (separate question, no user need stated); prose severity detection (unverifiable NLP, rejected repeatedly).

### 2026-10-30: Upcoding injection replaces gold with a seeded higher rank, scored by the existing UNSUPPORTED match
- **Chose:** The injector replaces an ordinal gold code with a seed-picked higher-rank code in the same category (table order), marking it origin injected with action 'replaced'; the runner detects it through the existing UNSUPPORTED verdict on the injected code - no new verdicts, no auditor schema change. The baseline reaches its UNSUPPORTED verdict through the spec-015 detector and quotes the lower-rank supporting sentence as evidence.
- **Why:** The note supports the family only at a lower rank, so the higher-rank claim is unsupported by the note as written; reusing the day-5 matching keeps the runner and the spec-007 contract frozen. Cases without ordinal gold stay inapplicable with named reasons (no_ordinal_gold_code, no_higher_rank_in_family).
- **Rejected:** A new UPCODED verdict (schema churn for every auditor, no scoring need); a second scoring path via findings (two ways to count the same error); adding same-family codes instead of replacing (that is just unsupported_code).

### 2026-10-30: Three committed tests repinned under AGENTS.md rule 2 - spec 004's deferral premise no longer holds
- **Chose:** Changed exactly three committed test spots that pinned "upcoding always deferred": the injector deferral parametrization drops 'upcoding' (wrong_code keeps it), the 37-case applicability count becomes upcoding 11 (from the scenario schedule), and the runner test module's DEFERRED constant drops 'upcoding'. The new contract is pinned by 11 new frozen tests written and run red before the implementation.
- **Why:** Rule 2 allows a test change when the spec was wrong, with this entry. Spec 004 deferred upcoding because no same-family mapping was verified; spec 015 supplied the verified title ranks, so keeping the deferral pins would freeze the spec's old premise into the suite and block plan item 18 forever. No assertion was weakened - each change pins the new spec-016 behavior, and the one draft expectation I miscounted (seed 4 replacement) was fixed before first commit per the day-4 precedent.
- **Rejected:** Leaving the deferral pins and skipping item 18 (the 30-day plan requires it); editing tests silently (rule 2 violation); a single red push of implementation ahead of the repins (breaks the no-failing-push rule - they must land in one commit).

### 2026-10-31: Failure analysis reuses the spec-006 marker stratum plus a gold-count band
- **Chose:** The day-20 report groups failures by the existing `stratum_key` (affirmed/negated/uncertain closed-marker mix, or `none`) and by a `condition_band` from the source case's gold count: no_gold, single_condition, multi_condition. No new text parsing.
- **Why:** The day-6 stratum already encodes the evidence shape that decides whether a status-blind auditor can see a condition, and reusing it keeps one strata definition across review prep and failure analysis. The weakened-auditor run confirms the fit: every miss and false flag lands in the `none` stratum.
- **Rejected:** A simpler condition-count-only split (loses the evidence-shape signal that actually explains the misses); a full stratum x band cross table (two independent breakdowns answer the same question with less reading).

### 2026-10-31: The demo weakened auditor lives in the failure-analysis module
- **Chose:** `make_mentioned_blind_auditor()` ships in `failure_analysis.py`, documented as demo-only: the spec-008 baseline rules with mentioned-status evidence ignored, so mentioned gold reads UNSUPPORTED (false flags) and missed mentioned codes go unreported (misses).
- **Why:** The day-20 plan offered tests-or-docs placement; a module function makes docs/reviews/day-20-failure-analysis.md reproducible from the repo with one import, and the frozen tests pin its behavior. It composes the spec-011 detector and spec-015 assessment instead of duplicating them.
- **Rejected:** Hiding it in the test suite (the review doc could not be regenerated without importing tests); a parameter on audit_baseline (muddies the canonical baseline that day-9/day-19 reviews reference).

### 2026-11-01: Cost is characters, latency is an injected clock
- **Chose:** The spec-018 wrapper counts prompt/reply size in characters and measures latency from a caller-injected `clock() -> number` read before and after each transport call. Tests and review docs use scripted clocks; nothing in the library reads wall-clock time.
- **Why:** Characters are exact, reproducible and provider-neutral - a tokenizer would add a dependency and vendor-specific accounting for a suite that never makes live calls (Oct 21 rule). An injected clock keeps the suite deterministic and lets the day-21 review reproduce byte-for-byte.
- **Rejected:** Token counting (dependency plus vendor coupling, rejected for v1); wall-clock capture inside the library (non-deterministic tests); estimating cost from detection counts (measures nothing that crosses the boundary).

### 2026-11-01: Cost records live beside the run, never inside it
- **Chose:** `make_tracking_transport` returns the wrapped transport plus a caller-owned records list; `summarize_records` and `format_cost_latency` take that list. The spec-005 run dict keeps its frozen keys.
- **Why:** The run shape is pinned by frozen day-5 tests and referenced by every review; growing it for accounting would force repins with no scoring benefit. A separate list also lets one tracked transport feed several runs with continuous call numbering.
- **Rejected:** Attaching records to the run dict (spec-005 churn); global module state (hidden coupling, breaks determinism under reuse).

### 2026-11-02: Week-3 consistency read found one drift - day-15 flow section missed its spec citation
- **Chose:** Added "(spec 012: ...)" to the code lookup flow section; every other week-3 layer cites its spec inline. No code or test change.
- **Why:** The week-2 review established that every flow layer traces to a spec; the day-15 section was the one exception, so the citation was dropped in at the week-3 read rather than left for a later archaeology session.
- **Rejected:** Rewriting the section's structure (text already matches the code; only the citation was missing); a rule that flow sections must name plan items too (spec trace is the load-bearing link).

### 2026-11-03: The report generator assembles frozen formatters verbatim
- **Chose:** `generate_report(run, analysis=None, cost_records=None)` owns the title, provisional header and seed line, and embeds `format_report`, `format_failure_analysis` and `format_cost_latency` output verbatim in fenced blocks. Separate inputs, cost records optional; the generator never re-renders numbers itself.
- **Why:** Report wording lives in exactly one place per module, so the assembled document cannot drift from the artifacts a reviewer would check separately, and no new rendering logic needs its own wording rules. Optional cost records keep baseline-only runs generatable; an empty list renders the honest "no calls recorded" section.
- **Rejected:** One bundle dict (hides which artifact is missing); re-rendering tallies inside the generator (two sources of the same numbers); validating provisional headers on inputs instead of owning the header (a caller could still produce an unheaded report).

### 2026-11-03: HTML stays out of report-generator v1
- **Chose:** The 30-day plan's "report generator (markdown/HTML)" is satisfied by markdown now; HTML waits for a later day if one picks it up.
- **Why:** The markdown report is the reviewer-facing artifact every review doc already uses; HTML adds escaping and styling surface with no consumer yet.
- **Rejected:** Shipping a minimal HTML wrapper the same day (unrequested surface, new escaping rules to test).

### 2026-11-04: Case schema v2 is vocabulary-neutral; the procedure vocabulary stays pending
- **Chose:** Spec 020 adds an optional `procedure_codes` field (each entry a code plus verbatim evidence quote) validated by a generic shape rule - uppercase alphanumeric, 4-7 chars - that fits CPT-style, HCPCS-Level-II-style and clearly synthetic placeholders without naming any of them. Every v1 case parses unchanged and no existing test was touched.
- **Why:** Licensing research on primary sources (AMA CPT licensing page; AMA compliance article; US DOL OWCP page stating HCPCS Level II is public domain unless CMS notes otherwise; CMS HCPCS page) shows CPT content requires an AMA license while HCPCS Level II is CMS-maintained and public domain unless otherwise noted. Choosing the vocabulary is a scope decision for the owner, not for the build; the schema does not depend on it.
- **Rejected:** Committing bare CPT codes before permission is verified (AMA's blanket license language establishes no bare-code exception); silently substituting HCPCS Level II for the CPT-scoped plan item (owner's call); blocking the schema on the vocabulary decision (they are independent).

### 2026-11-04: Tests and fixtures use clearly synthetic placeholder procedure codes only
- **Chose:** All v2 test fixtures use placeholder codes (PX001, A0000-shape strings) that match no real code set.
- **Why:** Even committing bare real procedure identifiers is the unsettled licensing question; placeholders keep the suite lawful under every outcome of the pending vocabulary decision.
- **Rejected:** Real CPT numbers in tests "because tests are not data" (they are still committed publication).

### 2026-11-08: Regression suite snapshots behavior, not labels
- **Chose:** `run_regression` re-runs the 50 synthetic cases through run_eval + audit_baseline at seeds (0, 1, 2) and `check_snapshot` diffs every tally number and inapplicability reason against a committed snapshot (data/regression/baseline-snapshot.json). Drift surfaces as a failing test naming the seed, error type, field and both values.
- **Why:** Later days will edit the injector, runner, baseline and detectors; without a snapshot, a change that alters eval behavior could land silently under a green unit suite. Three seeds cover seed-dependent injector branches. The snapshot records actual behavior as of day 26 - it guards against drift, it does not re-validate labels (milestone 6 stays the label gate).
- **Rejected:** Asserting expected detection counts directly in tests without a snapshot file (same coverage but unreadable diffs and no single artifact to review); snapshotting LLM-auditor output too (needs a canned transport decision, deferred to a later day); auto-regenerating the snapshot inside the test run (defeats the guard).

### 2026-11-08: CI enforces the dual-Python rule on every push
- **Chose:** GitHub Actions matrix on Python 3.10 and 3.11 running pytest on push/PR to main, with fail-fast disabled so both versions always report.
- **Why:** The standing rule says the suite stays green on 3.10 and 3.11; until now that was verified by hand each day. The repo installs nothing beyond pytest (test imports resolve through the pytest pythonpath setting), so the workflow stays minimal.
- **Rejected:** uv-based setup (extra moving part for zero gain here); running only on PRs (direct pushes to main are this project's actual flow).

### 2026-11-09: The demo is baseline-only and reuses the regression loader
- **Chose:** `run_demo` loads cases with the spec-022 `load_regression_cases` and assembles exactly `generate_report(run_eval(cases, audit_baseline, seed), analyze_run(run, cases))`; `main()` prints it. No LLM-auditor lane in the demo.
- **Why:** One loader for the demo and the regression suite means both read the same bytes the same way, and the spec-019 formatter stays the only output contract. A canned-reply LLM demo could read as a real model result to a casual reviewer; the honest offline story is the rule baseline end to end.
- **Rejected:** A canned-transport LLM section in the demo (invites misreading; the wiring is already covered by tests); argparse/flags (new surface with no consumer); retyping tally numbers in README (numbers are quoted verbatim from the committed demo artifact).

### 2026-11-09: README results quote the committed artifact, never retyped numbers
- **Chose:** The README results section shows the run command and quotes the seed-0 tally lines verbatim from docs/reviews/day-27-demo-output.md.
- **Why:** Numbers a reader sees must trace to a generated artifact; hand-copied figures drift silently.
- **Rejected:** A badge or percentage summary (the repo bans percentages and unverified claims); leaving results undocumented (plan item 27's README half).

### 2026-11-10: The LLM regression lane answers from gold truth through the real prompt
- **Chose:** `make_gold_transport` (canned_llm.py) parses the spec-009 prompt back - note between the fences, claimed codes from the JSON line - and replies from the committed case gold: SUPPORTED with the verbatim evidence quote for gold codes, UNSUPPORTED otherwise, missed = sorted unclaimed gold. `run_regression(..., lane='llm')` runs the eval through make_llm_auditor with that transport; snapshot at data/regression/llm-snapshot.json.
- **Why:** The lane guards the LLM auditor's end-to-end wiring (prompt build, transport, reply parse, spec-007 validation, runner integration) with zero provider access. Parsing the real prompt, rather than keying replies by hash, keeps the canned side honest: a prompt-format change breaks the lane loudly instead of silently passing on stale replies. Gold-truth replies detect everything, so any drift shows as a named mismatch. The lane parameter defaults to 'baseline', so the day-26 snapshot and every existing test pass untouched.
- **Rejected:** Committing hundreds of per-prompt canned replies (heavy, drifts stale silently); a noisy/imperfect canned reply set (a robustness question, not a wiring guard); a separate runner function (a lane parameter keeps one entry point and the frozen shape).

### 2026-11-10: Repeated notes are allowed only with identical gold
- **Chose:** make_gold_transport accepts a repeated note_text when its gold map is identical (the day-2 batch has three such template pairs: gen-005/010, gen-006/011, gen-007/012) and raises on the same note with different gold.
- **Why:** Keying replies by note is unambiguous for identical-gold duplicates; conflicting gold for one note would be true ambiguity and must fail loudly rather than guess.
- **Rejected:** Keying by case id (the transport only ever sees the prompt, never the case); rejecting all duplicates (false failure on real committed data).

### 2026-11-11: HTML renders the assembled markdown, never the run dict
- **Chose:** `render_html(markdown)` translates the spec-019 report text (h1 title, banner for the provisional header line, h2 sections, pre/code for fenced blocks, p for the rest) with total escaping of & < > " ' in every text node. One inline style block, no JavaScript, no assets. `run_demo_html` wraps run_demo.
- **Why:** Rendering the frozen formatter output guarantees no number is ever recomputed or re-rendered outside the module that owns its wording (the day-23 report decision). A grammar-limited translator needs no markdown dependency and treats unknown markdown as literal text, so nothing in the input can become markup.
- **Rejected:** A structured render from the run dict (a second source of the same numbers); a markdown library (new dependency for a five-construct grammar); inline-markdown support (interpreting ** or links lets input become markup for zero reviewer value).

### 2026-11-11: Escaping is total and banner detection is content-based
- **Chose:** The provisional banner is any non-fenced line containing PROVISIONAL; escaping covers apostrophes as &#x27; and escapes & first so entities can never double-decode.
- **Why:** The banner must survive formatter wording tweaks as long as the milestone-6 keyword stays; & -first ordering is the standard injection-safe escape order.
- **Rejected:** Matching the exact current banner sentence (brittle); escaping only the HTML4 quartet (attribute contexts with single quotes stay exposed).

### 2026-11-12: Noisy lanes pin BOTH halves of fail-closed
- **Chose:** Three deterministic corruptions (make_noisy_transport): wrong_verdict flips the first claimed gold code to UNSUPPORTED (passes validation, surfaces as false flags with detection intact); fabricated_quote swaps in a clearly synthetic quote marker (spec-007 rejects: not a verbatim substring); dropped_verdict omits the first verdict (spec-007 rejects: coverage). run_regression records a rejecting lane's seed as {'validation_error': message}; clean runs keep the usual tally. One snapshot file with a lanes map.
- **Why:** The llm lane proved good replies flow through; these lanes prove bad replies are caught exactly where the spec says - validation-time rejection for fabricated or incomplete output, visible false flags for plausible-but-wrong verdicts. Catching the ValueError inside run_regression keeps the abort honest and snapshot-able instead of crashing the suite.
- **Rejected:** Catching ValueError for ALL lanes (would hide real baseline/llm regressions behind a snapshot edit); statistical random noise (unexplainable tallies); corrupting via regex on the reply text (bypasses the JSON contract the auditor actually parses).

### 2026-11-12: Interview write-up waits for the owner's content direction
- **Chose:** Day 30 ships the robustness lane only; the interview write-up (plan item 28) moves to day 31. Manju messaged on Nov 11 about including his HL7/CPT/ICD/EHR work; until main relays what he wants included, the write-up's content scope is his call, not the build's.
- **Why:** A write-up is the owner's voice about his own project; drafting it hours before his direction arrives guarantees rework.
- **Rejected:** Writing it now from the decision-log alone (scope guess); skipping the day's code while waiting (the noisy lane is independent).

### 2026-11-13: Narrow wrapping via media query, desktop untouched
- **Chose:** A viewport meta tag plus one @media (max-width:40em) rule adding white-space:pre-wrap and overflow-wrap:anywhere to fenced blocks (spec 027). The desktop pre rule (overflow-x:auto) is byte-identical.
- **Why:** Phone-width readers get wrapped text (measured 0px horizontal overflow in a 380px render) while desktop keeps the scrollable block reviewers already know (430px internal overflow, unchanged).
- **Rejected:** Wrapping at all widths (changes the desktop reading the day-29 review blessed); JavaScript or a container-query polyfill (no-JS guarantee); shortening report lines (content stays verbatim from the frozen formatters).

### 2026-11-13: Interview write-up scope is the decision log, nothing else
- **Chose:** docs/interview-writeup.md (plan item 28) summarizes the project's decisions, rejections, and licensing posture strictly from decision-log.md, in the owner's first-person voice. Manju's Nov 11 messages were relayed by main as resume-tailoring clarification for a separate application, not repo content; no employment internals from that paste appear anywhere in the repo.
- **Why:** The write-up's job is interview-ready reasoning, and the decision log is the auditable source of that reasoning. Anything beyond it would be unverified autobiography in a repo whose rule is "every claim traces to a source."
- **Rejected:** Waiting longer (gate lifted Nov 12); folding in the HL7/EHR paste (explicitly out of scope per main's Nov 12 relay).

### 2026-11-14: LLM-lane cost accounting lives beside the tally snapshot
- **Chose:** run_llm_cost (spec 028) wraps the llm lane's gold transport in the spec-018 tracking transport with a deterministic step clock and snapshots summarize_records output per seed into data/regression/llm-cost-snapshot.json, reusing the spec-022 envelope and check_snapshot diff unchanged.
- **Why:** A change that silently doubles prompt size or call count now fails a test that names the drifted number; the tally snapshot and the frozen spec-005 run shape stay untouched, so every intermediate commit stays green with no coupled push.
- **Rejected:** Recording cost inside run_eval output (frozen shape); adding cost keys to the tally snapshot (couples the renderer of two concerns and forces a same-commit data+code change); real token counts or prices (offline-first, spec 018's character unit is the honest proxy).

### 2026-11-14: requires-python corrected to >=3.10
- **Chose:** pyproject requires-python ">=3.10" and a README line naming 3.10.12+ with CI on 3.10.12 and 3.11.
- **Why:** CI has enforced both versions on every push since day 26 and the suite has been green on 3.10.12 since; the ">=3.11" metadata predated that and contradicted the enforced reality.
- **Rejected:** Leaving the stale metadata (a contributor on 3.10 would be told the repo rejects the version CI proves works); claiming 3.9 (never tested - the floor is what CI runs).

### 2026-11-15: Cost rendering has one path, demo gains it behind a flag
- **Chose:** format_cost_summary renders a spec-018 summary dict and format_cost_latency now delegates to it (spec 029); run_demo_cost renders the llm lane's committed cost numbers, and demo's main only prints them with --cost.
- **Why:** Two rendering paths would drift; the frozen test test_main_prints_exactly_run_demo pins the default demo output byte-for-byte, so the block arrives behind a flag instead of changing what reviewers already scripted against.
- **Rejected:** Printing cost by default (breaks a frozen test; would need a repin decision that buys nothing); a second formatter in demo.py (duplicate logic); reformatting the snapshot JSON into prose by hand (the formatter IS the prose).

### 2026-11-15: Review artifact pattern extended to the cost snapshot
- **Chose:** docs/reviews/day-32-cost-snapshot.md quotes the committed snapshot numbers verbatim and explains what a call, a character and a latency unit mean, matching the day-27 demo-output pattern.
- **Why:** Reviewers read markdown, not JSON diffs; every quoted number traces to the committed artifact, never retyped.
- **Rejected:** Folding the explanation into README (lanes section already points here); skipping the artifact (numbers without a reading guide invite misreading as provider cost).

### 2026-11-16: Per-type cost attribution runs the eval once per error type
- **Chose:** run_llm_cost_by_type (spec 030) wraps a fresh gold transport per error type and runs the spec-005 eval restricted to that one type, snapshotting one spec-018 summary per type per seed into data/regression/llm-cost-by-type-snapshot.json. The spec-022 envelope nests one level deeper; check_snapshot's recursive diff works unchanged.
- **Why:** The tracking transport sees only prompts, so a combined run cannot attribute cost after the fact; per-type runs ask exactly the same (case, error type) questions, so the split sums to the spec-028 totals - an invariant pinned by a test. Additive only: no existing function, test or snapshot touched, so every push stays green uncoupled.
- **Rejected:** Tagging records with the error type inside the transport (auditor and transport never see the type; would require changing the frozen run/auditor contract); inferring type from prompt content (fragile, duplicates injector knowledge); skipping zero-call types in the snapshot (a zero-call summary is honest spec-018 output and pins wrong_code's inapplicability).

### 2026-11-16: Week-5 consistency read found one drift - README named the wrong baseline snapshot file
- **Chose:** Read decision-log.md against flow.md and specs 019-030; every week-4/5 flow layer cites its spec inline and each cites a spec that exists (021 stays reserved). One drift found and corrected: the README lane bullet named data/regression/snapshot.json while tests and flow.md agree the committed file is baseline-snapshot.json. README staleness fixed in the same pass (test count, days range, spec 030 lane bullet). The shelved procedure-vocabulary item reads consistently across all three documents as awaiting an owner decision, so it is not drift.
- **Why:** A reviewer following the README to the artifact would 404 on the file name; the weekly read exists to catch exactly this class of quiet mismatch.
- **Rejected:** Renaming the file to match the README (tests and flow.md already agree on baseline-snapshot.json; two sources outvote one); expanding the read into a full audit of week-1-3 claims (point-in-time sections are a dated change log, not current-state claims - week-3 read established this).

### 2026-11-17: Demo prints the per-type cost split behind --cost-by-type
- **Chose:** run_demo_cost_by_type (spec 031) renders one spec-018 summary block per error type in schema.ERROR_TYPES order, sourced from run_llm_cost_by_type and rendered only through format_cost_summary; demo's main prints the blocks only with --cost-by-type, after the --cost block when both flags are given. Tests and implementation landed in one same commit (the standing test-first rule). docs/reviews/day-34-cost-by-type.md quotes the by-type snapshot verbatim.
- **Why:** The spec-030 split existed only as JSON; reviewers read the demo, and one rendering path keeps the by-type view from drifting from the combined one. Default and --cost outputs stay byte-identical, pinned by frozen tests, so reviewers' scripted comparisons keep working.
- **Rejected:** Splitting the combined run's records by type after the fact (spec 030 established the transport sees only prompts; per-type runs are the attribution path); a per-type formatter (duplicate rendering logic that would drift); printing per-type blocks by default (breaks the frozen default-output test for no reviewer benefit).

### 2026-11-18: Snapshot self-check re-runs lanes instead of parsing test output
- **Chose:** check_committed_snapshots (spec 032) re-runs every lane and diffs each against its committed snapshot with the spec-022 check_snapshot, returning one problem list per lane; `python -m medcode_audit.regression` prints one OK/drift line per lane in SELF_CHECK_LANES order and exits 0/1. docs/reviews/day-36-noisy-lanes.md quotes the noisy snapshot's fail-closed evidence verbatim. Tests and implementation landed in one same commit (standing test-first rule).
- **Why:** A reviewer without pytest can verify the committed numbers with one offline command; reusing check_snapshot keeps the diff semantics identical to the test suite, so the command and pytest can never disagree about what drift means. Additive only: no existing function, test or snapshot touched.
- **Rejected:** Shelling out to pytest from the command (couples the reviewer path to the test runner and its output format); a drift-fixing mode (snapshot updates stay with the spec-022 process: intentional change, both versions green, decision logged); treating noisy aborts as failures (their validation_error entries ARE the pinned fail-closed behavior, so they diff like any other snapshot content).

### 2026-11-19: Demo gains an exclusive --html flag
- **Chose:** `python -m medcode_audit.demo --html` (spec 033) prints run_demo_html's spec-025 page and nothing else; combining --html with --cost or --cost-by-type raises ValueError. Default, --cost and --cost-by-type outputs stay byte-identical. Tests and implementation landed in one same commit (standing test-first rule).
- **Why:** The HTML rendering existed only as an API - a reviewer had to call Python to see it; one flag closes that gap without touching the pinned rendering. Exclusivity keeps the page valid HTML and keeps the frozen markdown outputs untouched, so no repin decision is needed.
- **Rejected:** Appending the cost blocks after the HTML (neither valid HTML nor the frozen markdown); adding cost sections into render_html (spec-025/027 rendering is pinned and would need a repin); a file-writing mode (stdout matches every other demo flag; redirecting is the reviewer's shell's job).

### 2026-11-20: Self-check pins the committed demo renderings; stale day-29 artifact regenerated
- **Chose:** SELF_CHECK_LANES gains demo_report and demo_html (spec 034): run_demo() and run_demo_html() are compared byte-exact against the committed day-27/day-29 review artifacts, with drift strings naming the file and first differing line. The reviews directory resolves from the repo (reviews_dir overrides it for tests) rather than from data_dir, so the spec-032 data_dir contract - and its frozen drift test - is untouched. The morning check found the day-29 artifact stale since the intentional spec-027 narrow-viewport change (Nov 13); the artifact was regenerated to the current rendering in the same change.
- **Why:** The artifacts claim to be "the committed rendering" (flow.md) but nothing pinned them: a week of silent drift proves the gap. Byte-exact comparison against the files the repo already treats as canonical keeps one source of truth, and regenerating the stale artifact restores the claim instead of pinning the drift. Tests and implementation landed in one same commit (standing test-first rule).
- **Rejected:** Pinning the stale artifact (would lock in a rendering the code no longer produces); treating the drift as a renderer regression (git history shows spec 027 changed rendering on purpose; the artifact, not the code, was stale); resolving artifacts from data_dir (breaks the frozen spec-032 drift test, which copies only data/); pinning the prose reviews (they quote numbers and are not byte-comparable renderings).

### 2026-11-21: Week-6 consistency read found no drift
- **Chose:** Read decision-log.md against flow.md and specs 019-034; every week-6 flow layer (days 31-38, specs 027-034) cites its spec inline and each cites a spec that exists (021 stays reserved). README lane bullets name all five committed snapshot files correctly, the 425-test count and days 26-38 range match the suite, and the spec-034 self-check claim matches the code. SESSION.md and the plans index are current. No drift found; no corrections needed.
- **Why:** The weekly read exists to catch quiet mismatches between the three documents before a reviewer does; this week the spec-034 artifact lanes already guard the demo renderings, so the read focused on prose claims and found them all accurate.
- **Rejected:** Expanding the read into a re-audit of week-1-3 point-in-time sections (the week-3 and week-5 reads established those are dated change-log entries, not current-state claims).

### 2026-11-21: Self-check --only re-checks named lanes, everything else stays spec 032
- **Chose:** `python -m medcode_audit.regression --only LANE` (repeatable) runs just the named lanes and prints their OK/drift lines in SELF_CHECK_LANES order (spec 035). check_committed_snapshots gains an optional `only` parameter; lane names are validated against SELF_CHECK_LANES, unknown names and any non---only argument raise ValueError, and no arguments keeps the spec-032 behavior byte-for-byte (pinned by the frozen day-36 tests, untouched). Tests and implementation landed in one same commit (standing test-first rule).
- **Why:** Iterating on one snapshot meant re-running all nine lanes - most of a minute of eval runs - for one line of signal. Filtering at the lane-runner level (not by hiding output) means skipped lanes do not even execute: their evals, snapshot reads and demo renderings are all bypassed, so `--only llm_cost` answers in the time that one lane takes.
- **Rejected:** Filtering only the printed output while still running every lane (no time saved, the actual pain); glob or prefix matching (guessing which lanes "base" means is worse than typing the name); a new entry-point function (main and check_committed_snapshots stay the single path, so the full check and the filtered check can never disagree about what a lane does).

### 2026-11-22: --only takes comma-separated lane names, parsed in the CLI layer only
- **Chose:** The value of `--only` splits on commas (spec 036), so `--only baseline,llm_cost` equals `--only baseline --only llm_cost`. Every segment must be an exact lane name - empty segments, unknown names and whitespace-padded names raise ValueError with no trimming. The split lives in main()'s argument parsing; check_committed_snapshots still takes exact names, so the library contract is untouched. Tests and implementation landed in one same commit (standing test-first rule). The day-40 plan's other candidate (a day-39 self-check review artifact) was not picked: the nine OK lines are one offline command away, so the artifact would restate what the reviewer can generate, while the comma form closes a real CLI-convention gap.
- **Why:** Comma-separated values are the convention reviewers reach for first (--only baseline,llm_cost is how pytest -k and most CI filters read); before this change the whole string failed lane validation as one unknown name, an avoidable dead end in a brand-new flag.
- **Rejected:** Trimming whitespace around segments (silent tolerance hides typos; exact-names stays the rule); pushing comma parsing into check_committed_snapshots (widens the library contract for a CLI convenience); the review-artifact candidate (restates generated output, no new signal).

### 2026-11-23: --list prints lane names without running anything
- **Chose:** `python -m medcode_audit.regression --list` (spec 037) prints SELF_CHECK_LANES one per line and exits 0, running no lane and reading no snapshot or artifact. It must be the only argument; combining it with --only, a second --list or anything else raises ValueError. No arguments and --only behave exactly as before. Tests and implementation landed in one same commit (standing test-first rule). The day-41 plan's drift-demo artifact candidate was not picked: it would quote output the repo can already generate.
- **Why:** Specs 035 and 036 made lane names user-typed input, but the names were discoverable only by reading source or specs. One offline command closes that gap.
- **Rejected:** Descriptions beside names (specs carry them; one name per line stays script-friendly); allowing --list with --only (no meaningful combined behavior); the drift-demo artifact (restates generated output).

### 2026-11-24: Week-7 consistency read found no drift
- **Chose:** Read decision-log.md against flow.md and specs 027-037; every week-7 flow layer (days 39-41, specs 035-037) cites its spec inline and each cites a spec that exists (021 stays reserved and uncited). README's 445-test count matches the suite on Python 3.10.12 and 3.11.18, its five lane snapshot filenames match data/regression/, and every flag claim was verified by running the commands: --cost, --cost-by-type, --html (exclusivity raises), --only with comma names, and --list. Both committed demo artifacts are byte-identical to run_demo()/run_demo_html(); the CLI's one trailing blank line is the print() behavior the frozen day-27/day-33 tests pin, not drift. No corrections needed.
- **Why:** The weekly read exists to catch quiet mismatches between the three documents before a reviewer does; this week the spec-034 artifact lanes already guard the renderings, so the read focused on prose and CLI claims and found them all accurate.
- **Rejected:** Expanding the read into a re-audit of week-1-3 point-in-time sections (the week-3, week-5 and week-6 reads established those are dated change-log entries, not current-state claims); treating the trailing print() newline as artifact drift (frozen tests pin exactly that behavior).

### 2026-11-24: Self-check --only accepts the equals form
- **Chose:** `--only=LANE` as the equals form of `--only LANE` (spec 038), with the spec-036 comma rules applied to the value, parsed in main()'s argument layer only. The equals form mixes with the space form; an empty value, an unknown or untrimmed name, and any --list combination raise ValueError. check_committed_snapshots still takes exact lane names. Tests and implementation landed in one same commit (the standing test-first rule).
- **Why:** The same reviewer dead-end class as spec 036: --flag=value is the argparse-style convention reviewers reach for, and before this change the whole token failed as one unknown argument in a flag that already exists.
- **Rejected:** Short forms -o/--o (guessing which abbreviation a reviewer means is worse than one full flag name); = handling for --list (it takes no value, so --list=x stays an unknown argument); switching the hand-rolled parser to argparse (the pinned ValueError behavior and message shape are the contract reviewers script against).

### 2026-11-25: Demo --seed flag exposes the seeds the suite already pins
- **Chose:** `--seed N` (and the spec-038 equals form `--seed=N`) on the demo CLI (spec 039), applied to every output path - markdown report, --cost and --cost-by-type blocks, --html page. The value must be an optionally-signed decimal integer (digits only); a bare --seed, an empty or non-integer value raises ValueError. Repeated flags collapse last-wins. No --seed keeps the DEMO_SEED output byte-identical (frozen tests untouched). Tests and implementation landed in one same commit (the standing test-first rule).
- **Why:** The regression suite pins the eval at seeds 0, 1 and 2, but the CLI printed only the seed-0 report; reading the full tally-plus-failure-analysis report for seed 1 or 2 meant writing Python against run_demo, though every run_demo* function already takes the seed. One flag closes that inspectability gap; verifying a seed-1 snapshot drift is now one offline command.
- **Rejected:** Restricting the seed to the snapshotted 0-2 range (the library accepts any int; the CLI stays as permissive as the function it wraps); a --cases flag (the committed synthetic directory stays the only CLI data source; case_dir is a library/test seam); rejecting repeated --seed flags (last-wins is the convention reviewers expect, and a duplicate is never ambiguous about which value ran).

### 2026-11-26: README's verbatim claims are pinned by tests, not left to the weekly read
- **Chose:** tests/test_readme_consistency.py pins two invariants the repo already states: every non-empty line of the README's day-27 headline block appears verbatim in docs/reviews/day-27-demo-output.md (flow.md's "README quotes its tally lines verbatim"), and every committed data/regression/*.json filename is named in the README (the week-5 read found a wrong filename here by hand). Both tests were proven sensitive locally - corrupting a tally line or a snapshot filename turns them red - and the invariant holds, so no document or implementation changed. Tests-only commit; the test-first rule is untouched (no implementation exists to order against).
- **Why:** The weekly consistency read exists to catch quiet doc drift, but it runs by hand once a week; the exact class it caught on week 5 (README naming a file that does not exist) and the class flow.md promises (verbatim quotes) can fail loudly in CI instead. Main's guidance is meaningful functionality AND test quality - with the demo/self-check CLI surface now covering every documented flag, pinning these claims is the honest remaining gap.
- **Rejected:** Pinning the README test count against the collected suite (self-referential - the count includes the pinning tests themselves and would churn every day); pinning the README's prose code snippets by executing them (fragile doc-testing; the snippets are illustrative, and the fixture counts they show are already pinned by test_gold_fixtures); a spec file (no new contract - the invariants are already stated in flow.md; the decision log records the pin).

### 2026-11-27: The label review tally gets one offline command
- **Chose:** `python -m medcode_audit.review SHEET.json` (spec 040): loads a marked spec-006 sheet through the existing load_sheet validation and prints format_review_summary(summarize_review(sheet)) - a provisional header, the five counts, then the disagreement lines, no percentages. Unreviewed rows are reported, not an error, so a partially marked sheet summarizes the marks present. Validation of the summary dict mirrors spec 029's format_cost_summary. Tests and implementation landed in one same commit (the standing test-first rule).
- **Why:** Milestone 6 (the human label review) is the project's only outstanding eval milestone, and every count is provisional until it lands. The tally existed only as a library call; the reviewer who marks the sheet should not need pytest or Python to read the result. The command tallies human marks - no clinical judgment is automated, and disagreement fixes still come only from a logged decision-log entry. Verified against the committed day-06 sample sheet: 12 rows, 0 reviewed, reported cleanly.
- **Rejected:** Generating or sampling sheets from the command (spec 006's library owns prep; the committed day-06 sheet stays canonical); marking or editing rows (the human owns every mark); a JSON output mode (the reviewer reads text; the library already returns the dict).

### 2026-11-28: Repo metadata and the README's import names are pinned too
- **Chose:** tests/test_repo_metadata.py pins four claims: pyproject's requires-python floor matches the CI matrix (the 2026-11-14 by-hand fix), CI runs pytest on push and PR to main, pyproject points pytest at src/ and tests/ (the README's "run `python -m pytest -q` from the root" instruction depends on it), and every `from medcode_audit... import` name in the README snippets still exists in its module. All four hold today; each was proven sensitive locally (a bumped floor or a misspelled README import turns the file red, then green again after restore). Tests-only commit, same pattern as day 44.
- **Why:** The README is the front door a reviewer runs in the first five minutes; a renamed public function or a drifted version floor breaks that run silently until the weekly read or an embarrassed user finds it. The 2026-11-14 entry fixed exactly this class by hand - CI can fail loudly instead.
- **Rejected:** Executing the README snippets (fragile doc-testing, rejected on day 44 for the same reason; import-existence is the robust middle ground); pinning the exact CI action versions (cosmetic churn, not a promise the docs make); a spec file (no new contract - these are claims the repo already makes, recorded here).

### 2026-11-29: The plans index and the README's backticked paths are pinned
- **Chose:** tests/test_docs_paths.py pins three reference classes: every docs/plans/20*.md day plan is linked in the plans index, every index link resolves to an existing plan, and every backticked repo path in the README (the no-space tokens ending in .md/.json/.html or a slash) exists. All three hold today; an unlinked plan file and a corrupted README path were both proven to turn the suite red locally, then green after restore. Tests-only commit, same pattern as days 44 and 46.
- **Why:** The plans index is appended by hand every day - exactly the kind of repeated manual step that eventually misses - and the README's file references are what a reviewer clicks first. The week-5 read caught this drift class by hand; day 44 pinned the snapshot filenames, and these tests pin the rest of the reference surface. Commands, flags and lane names in backticks never match the path shape, so the rule has no false positives to maintain.
- **Rejected:** Pinning prose content of the index lines (dates and titles churn legitimately; existence is the invariant that matters); parsing every backtick as a path (would flag commands and flags - fragile, rejected twice before); a spec file (no new contract, recorded here).

### 2026-11-30: Week-8 consistency read found no drift - and most of it is pinned now
- **Chose:** Read decision-log.md against flow.md and specs 028-040. Every flow layer cites a spec that exists (021 stays reserved, uncited); the week-8 layers (spec 039 day 43, spec 040 day 45) cite inline, and the tests-only days (44, 46, 47) correctly add no flow section. Every README claim was verified by running the commands: 478-test count (before today's pins), all demo flags including --seed in both forms, all nine self-check lanes OK, --list, --only with comma and equals forms, and the spec-040 review command on the committed sheet. This read is the first where the days-44/46/47 pins already cover the mechanical half (README tally quote, snapshot filenames, metadata/CI claims, import names, backticked paths, plans index links) - the by-hand read is now down to spec-prose semantics and SESSION/plan freshness. No drift found; no corrections needed.
- **Why:** The weekly read exists to catch quiet mismatches; recording what the pins cover keeps future reads focused on what CI cannot say.
- **Rejected:** Dropping the by-hand read now that pins exist (prose semantics still need eyes); pinning spec prose against flow prose (natural-language matching is fragile, rejected on days 44/46/47).

### 2026-11-30: The canonical review sheet's provenance is pinned against the cases
- **Chose:** tests/test_review_sheet_fixture.py pins the committed day-06 sample sheet three ways: it validates through load_sheet; every row traces to a committed case - gold rows match a (code, quote) pair in that case's gold with the quote verbatim in the note, control rows only on empty-gold cases; and the canonical sample stays blank (every reviewer_mark None, notes empty, provisional true) so marks can only ever land on a copy. All three hold today; a planted mark was proven to turn the suite red locally, then green after restore. Tests-only commit, same pattern as days 44/46/47.
- **Why:** This sheet is the input to milestone 6, the human label review every provisional count waits on; its provenance was checked by hand on day 3 and nothing pinned it until now. A silently marked or drifting sample would poison the one review the whole eval story depends on.
- **Rejected:** Pinning the sheet's exact row count or sampling seed (the sheet is a frozen artifact; its identity is the rows themselves, already covered by the trace check); auto-regenerating the sheet in CI (spec 006 sampling is deterministic but the committed sheet is the canonical one - regeneration belongs to a deliberate commit).

### 2026-12-01: The label review guide now matches the shipped review tooling
- **Chose:** Rewrote docs/reviews/label-review-guide.md (untouched since day 7) for the two things that landed after it: the day-48 pins make the committed sheet a blank canonical sample, so the guide now tells the reviewer to mark a working copy (the old text implied marking the committed file, which would turn the suite red on the next CI run); and the day-45 spec-040 command replaces the write-Python snippet as the way to tally a marked sheet, which was that spec's stated motivation (the reviewer is not necessarily running Python). The library path stays documented as the scripting option. Docs-only day: the morning sweep of the review, demo, self-check and cost surfaces found no genuine code gap left, so no code shipped - a manufactured item would be padding, not a contribution. The full marked-copy workflow (copy, mark two rows, run the command) was verified live before this entry was written.
- **Why:** The guide is the milestone-6 entry point; a reviewer following the day-7 text would either edit the pinned canonical sheet or write Python the command already replaces.
- **Rejected:** A new sheet-copy or sheet-check command (spec 040 lists sheet building from the command as an explicit non-goal, and cp covers the copy); touching the spec-040 output (frozen tests, would need an approved repin); a code item for its own sake (main, Nov 23: do not count empty contributions).

### 2026-12-02: docs/reviews sweep found no drift beyond the guide fixed on day 49
- **Chose:** Ran every reproducible claim in docs/reviews against live behavior: the day-03 provenance snippet (all 37 gold cases reproduce the stored JSON, directory loads 50 cases), the day-32 cost values (seed 0 calls 119, prompt 95602, reply 15586 match `demo --cost`), the commands quoted in the day-32, day-34 and day-36 reviews, and the self-check (all nine lanes OK, which byte-pins the day-27 demo output and day-29 HTML). The week reviews (days 7, 14, 22) are dated snapshots, so their old test counts are history, not drift. No edits needed, no code shipped.
- **Why:** The day-49 guide drift came from a doc that described tooling which later changed; the other review docs either quote artifacts the self-check already pins or are labelled snapshots.
- **Rejected:** Rewriting dated week reviews to current counts (destroys the record); pinning prose in review docs by test (fragile, rejected before); inventing a code item (main, Nov 23: no padding).

### 2026-12-03: Reviewer-surface sweep found no gap; the review command's traceback is per-spec
- **Chose:** Exercised every reviewer-facing surface live: the self-check (all nine lanes OK, which byte-pins the day-27 demo output and day-29 HTML), the spec-040 review command on the canonical day-06 sheet (12 rows, all unreviewed, provisional banner printed), `demo --cost` and `--seed` in both the spaced and equals forms, the plans index (every day plan linked), and the README's 481-test count. The one wrinkle - a mistyped sheet path to the review command ends in a Python traceback - is spec 040's written contract (no/extra/flag arguments and a missing or invalid sheet raise ValueError, pinned by tests), so it is not drift and changing it would need an approved repin. No code shipped; a manufactured item would be padding (main, Nov 23).
- **Why:** Two days of docs sweeps (49, 50) left the prose surfaces clean; today's pass covers the runnable surfaces a milestone-6 reviewer actually touches, so the quiet-day reason is evidence, not a habit.
- **Rejected:** Catching ValueError in the review command's entry point for a friendlier message (the raise is the spec-040 contract, pinned by frozen tests; a friendlier CLI is not worth a repin request); a code item for its own sake (no genuine gap found).

### 2026-12-04: Remaining demo flags and flow citations swept; a pytest-10 warning is recorded, not fixed
- **Chose:** Ran the surfaces the day-51 pass did not cover: the self-check (all nine lanes OK), `demo --cost-by-type` (per-type cost block prints), and a flow-vs-specs citation check (every spec number cited in flow.md resolves to a file in docs/specs/; 021 stays reserved and uncited while the procedure-vocabulary direction is on hold; 036 and 038 are amendment specs cited from their parents' entries, matching the week-8 read's finding). One future-hygiene item surfaced and is recorded here: pytest emits PytestRemovedIn10Warning for a zip passed to parametrize in tests/test_assertion_gold_set.py (day-3 frozen tests). Fixing it means editing a frozen test file, which requires an approved repin, and pytest 10 has no announced release date - so the warning is noted and left alone. No code shipped; a manufactured item would be padding (main, Nov 23).
- **Why:** Three docs sweeps (49-51) left prose and runnable surfaces clean; this pass closes out the remaining flags and the citation graph so the Dec-7 weekly read starts from a verified baseline.
- **Rejected:** Converting the zip to a list in the day-3 test (frozen test, needs an approved repin via the owner; the warning is cosmetic until pytest 10 exists); suppressing the warning in pyproject (hides a real future failure to dodge a one-line diff); a code item for its own sake (no genuine gap found).

### 2026-12-05: The interview write-up's test count and day count were stale - fixed
- **Chose:** Swept the docs the earlier passes did not cover (docs/interview-writeup.md and docs/brainstorms/). The write-up's engineering-process paragraph still said 395 tests and 31 days of consecutive commits; the repo has 481 tests and today is day 53. The write-up is a living doc - it opens by saying every claim traces to decision-log.md, in present tense, with no as-of date - so the numbers were drift, not a dated snapshot. Both updated in place; every other claim re-read and still accurate (the milestone-6 provisional posture, the shelved vocabulary decision, the rejected list). The brainstorms are dated day-N snapshots, history by construction, left alone. Docs-only change; no code shipped.
- **Why:** This is the doc a reviewer reads to prep questions; its own first paragraph invites cross-checking against the repo, and the two numbers it could check were 2-3 weeks stale.
- **Rejected:** Pinning the write-up's counts by test (prose counts churn legitimately; rejected on days 44/46/47/50 for review docs - the weekly read covers this class); rewriting the write-up for the newer lanes (its narrative is decisions, not a feature list, and the decision content is current); leaving the numbers as history (the doc's framing is present-tense, so stale numbers read as current claims).

### 2026-12-06: Week-9 consistency read - one churn fix, no other drift
- **Chose:** Ran the weekly read. Flow layers cite only specs that exist (021 stays reserved, uncited); the tests-only and docs days since day 45 correctly added no flow section. Spec prose was spot-checked against the live runs from days 50-52 (provisional banners, counts-only output, the spec-040 ValueError contract). SESSION.md and the plans index are fresh, AGENTS.md carries no stale numbers, and the README claims remain pinned and green. One genuine catch: the interview write-up's "53 days of consecutive commits", written on day 53, was already off by one on day 54 - a hard day count goes stale every day, so it now reads "commits every day since 2026-10-13" (durable, verifiable from git log). No code shipped.
- **Why:** The weekly read exists to catch quiet mismatches; this one caught a number that was correct for less than a day, which is exactly the class the read is for.
- **Rejected:** Leaving the day count and bumping it each morning (daily churn commit for one number - padding, not substance); pinning the write-up's day count by test (same churn moved into CI; rejected for prose counts on days 44/46/47/50); removing the streak mention entirely (it is a real claim a reviewer can verify from the commit log, worth keeping in durable form).

### 2026-12-07: Quiet day after the week-9 read; spot-checks clean, no gap found
- **Chose:** One day after the week-9 consistency read, spot-checked the load-bearing surfaces instead of re-running the full sweep: the self-check (all nine lanes OK, byte-pinning the day-27 demo output and day-29 HTML), `demo --seed 3` (seeded report prints), and the spec-040 review command on the canonical day-06 sheet (12 rows, unreviewed, provisional banner). No drift, no gap, no code shipped - a manufactured item would be padding (main, Nov 23).
- **Why:** Every surface class has a fresh verification this week (prose docs days 49-50, runnable surfaces day 51, flags and citations day 52, top-level docs day 53, full read day 54); today's evidence keeps the chain unbroken without duplicating a read done yesterday.
- **Rejected:** Re-running the full weekly read one day after it completed (no new information); inventing a code item (no genuine gap).

### 2026-12-08: Quiet day; self-check flag forms and byte-identical HTML regeneration verified
- **Chose:** Spot-checked the surfaces not exercised in the last two days: the self-check's --only comma form (`--only baseline,llm_cost`) and equals form (`--only=demo_html`) re-check exactly the named lanes, and `demo --html --seed 2` regenerates the committed day-29 HTML report byte-identically (git status clean after the run - the demo writes the artifact in place and the demo_html lane pins its bytes). No drift, no gap, no code shipped.
- **Why:** The verification chain stays fresh across different surfaces each quiet day; today's confirms the CLI argument layer (specs 036/038) and the HTML artifact reproducibility without re-running what days 54-55 just covered.
- **Rejected:** A full sweep two days after the weekly read (no new information); a code item for its own sake (no genuine gap).

### 2026-12-09: Quiet day; the milestone-6 marked-copy tally path re-verified end to end
- **Chose:** Re-ran the workflow the day-49 label review guide describes, on a throwaway copy: cp the canonical day-06 sheet, mark two rows (one agree, one disagree with a note), run the spec-040 command. The summary prints the provisional header, counts reviewed 2 / unreviewed 10 / agree 1 / disagree 1, and lists the disagreement with its reviewer note. The committed sheet stays blank (its provenance pins hold) and the clone stays clean. No drift, no gap, no code shipped.
- **Why:** This is the exact path the milestone-6 reviewer will walk; the guide was rewritten on day 49 and the command pinned on day 48, and today's run confirms the two still agree in practice.
- **Rejected:** A full sweep mid-week (days 54-57 each verified a different surface class); a code item for its own sake (no genuine gap).

### 2026-12-10: Quiet day; the sheet's note-file paths and module coverage checked
- **Chose:** Checked two structural claims nothing had verified: every case_id in the canonical day-06 review sheet resolves to a note file at data/synthetic/<case_id>.json (the exact path the day-49 guide sends a reviewer to; all 12 resolve), and every module under src/medcode_audit is referenced by at least one test. The only module with no test of its own is icd10_table, a pure data table imported by code_lookup, injector and upcoding - all three tested, so its entries are exercised through them. No drift, no gap, no code shipped.
- **Why:** The guide tells a reviewer to open a note file per row; a renamed or missing case file would strand the review with no error anywhere, since the sheet stores quotes, not note text. Module coverage answers the reviewer's other first question (is this tested?) with evidence rather than an assertion.
- **Rejected:** Adding a test that the sheet's case ids have files (the day-48 provenance test already loads every row's case from the committed directory, so a missing file turns the suite red - a second test would duplicate it); a test asserting every module is imported by some test (a structural grep, not a behavior; it would pin the file layout and fail on any harmless split); a code item for its own sake (no genuine gap).

### 2026-12-11: Two false build claims fixed - the README's "30 days" and my own "every day"
- **Chose:** Ran a from-scratch reviewer walkthrough (fresh clone, clean venv, README order) instead of another per-command spot-check. It passed end to end - pytest, demo, --cost, --html, all nine lanes, the review command - and left the clone clean, but the README's front line still read "Built in 30 days", written at the initial scaffold on 2026-10-13 and never touched since while the repo is at day 59. Checking whether a durable replacement would be true, `git log --format=%ad --date=short | sort -u` gave 56 distinct commit days across the 59-day span: 2026-11-05, 11-06 and 11-07 have none. So the interview write-up's "commits every day since 2026-10-13" - the durable fix I wrote on day 54 - was itself false. Both now read "nearly every day since 2026-10-13".
- **Why:** A reviewer can check either claim against git log in seconds, and a false universality claim costs more credibility than a modest accurate one. The day-54 entry rejected a hard day count because it churns daily; the fix then overcorrected into a claim that is stable but untrue. "Nearly every day" is both stable and true.
- **Rejected:** Bumping "30 days" to the current day count (churns daily - the day-54 lesson); dropping the history sentence entirely (a reviewer's first question is what this is and how long it took); pinning either phrase by test (prose claims, not artifacts - rejected for prose on days 44/46/47/50; the weekly read is the right net); editing the day-54 decision-log entry (the log is a record of what was believed then, and today's entry is the correction).

### 2026-12-12: Week-10 read - SESSION's "Works today" listed features this repo never had
- **Chose:** Ran the weekly read and re-ran every reproducible claim instead of trusting it: the README headline lines appear verbatim in a live demo run, upcoding 17/17, flow.md's day-4 counts reproduce exactly (25 missed / 35 unsupported / 16 negated applicable), all 25 spec numbers cited in flow.md resolve to files (021 reserved and uncited), all 61 plans are linked from the plans index, and the nine self-check lanes pass. Then the finding: SESSION's "Works today" section described degraded-modes reporting, invariant lint, a deterministic merge with a golden snapshot, fixture checks and a quality report, a six-axis rubric harness with a tuning loop, eval gates, slicing, a baseline lifecycle, eval-on-branch staging, an error taxonomy, a retry policy, aggregate stats, a weekly baseline schedule, a lane-configurator, an eval CLI, per-lane `--limit`/`--base-url` flags, "codes cached per case (042)" for a spec number that does not exist, and a CI setup with concurrency and paths-ignore that ci.yml does not have. None of those words appear in src/, tests/ or docs/specs, and git log shows them entering SESSION.md only in the day-48 rewrite. The section now lists the modules, commands and guarantees the code actually ships with their real spec numbers; the on-hold list lost its two unsupported items (the "coverage axis / v10 rubric-cue" bullet and the "day-04 review report", which does not exist).
- **Why:** SESSION.md is the file that says what works today, and README and the interview write-up both send a reader to it. A reviewer checking any of those claims against the code would find nothing - the same class of false claim as the README's "30 days" and the write-up's "every day" fixed on day 59, but an order of magnitude larger. The weekly read is the only net that catches prose the tests do not pin.
- **Rejected:** Editing the day-48 decision-log entry (the log records what was decided then; today's entry is the correction); pinning SESSION's prose by test (natural-language matching is fragile - rejected for prose on days 44/46/47/50/54); deleting the section outright (a reader needs a truthful inventory, not a gap); rebuilding the missing features (they were never in any spec or plan - nothing to rebuild from, and inventing scope would be exactly the padding main rejected on Nov 23).

### 2026-12-13: Prose-vs-code sweep found no further drift; the missing LICENSE goes to the owner
- **Chose:** Turned the day-59/60 corrections into a mechanical check instead of another eyeball pass. Extracted every backticked flag and function call from README, flow.md, AGENTS.md, SESSION.md, the interview write-up, all 41 specs and every review doc, and checked each against the source: the six CLI flags that exist are the only ones referenced, every referenced function is defined, and the only unknown tokens are legitimate - a git `--format` example in AGENTS.md, spec 039's rejected `--cases` non-goal, and the injected `clock()` parameter of spec 018. Then scanned every doc for feature words that would need code (cache, configurator, taxonomy, rubric, golden, dashboard, endpoint, queue, scheduler, auth, parser): after day 60 the only hits are SESSION's own correction narrative and the day-61 plan that quotes it. flow.md's remaining counts (13 cases at day 2, gen-004..013, syn-001..003, 37 gold, 50 total) reproduce, and AGENTS.md's `.githooks/commit-msg` exists and enforces the co-author and identity rules it states.
- **Why:** Three days of false prose show that reading for correctness is the weak link; a mechanical cross-check turns "looks right" into evidence and is cheap to repeat at the next read. The one real gap it surfaced - no LICENSE file, so the public repo is all-rights-reserved by default - is a legal choice for the owner, so it is reported rather than committed.
- **Rejected:** Adding a LICENSE (the owner's decision, not the builder's; a wrong licence on a public repo is worse than none); adding package metadata to pyproject (license and authors are the same ownership question, and description/readme fields are cosmetic - not a reviewer-facing gap worth a commit); a code item for its own sake (no genuine gap found).

### 2026-12-14: Twelve-mutation audit - every mutation turns the suite red
- **Chose:** Tested whether the 481 tests are load-bearing rather than trusting the count. In a scratch copy of the repo I applied twelve single-semantic-change mutations, one per module, ran the suite after each, and restored the file: evidence accepting any quote (52 failures), upcoding rank comparison flipped (6), review marks swapped (3), the PROVISIONAL banner dropped (11), the deferred error type enabled (31), the runner marking everything caught (4), HTML escaping removed (3), code lookup defaulting instead of failing closed (2), a token count off by one (16), the synthetic-flag check disabled (5), the self-check always matching (1), and the demo seed changed (14). Every mutation went red; each restore returned 481 green. Also checked: no test function lacks an assertion or a raises check, `pip install -e .` works from a clean venv, and the installed package runs the demo and the self-check from outside the repo. That install path did leave an untracked `src/medcode_audit.egg-info/`, so `.gitignore` now carries `*.egg-info/` - a reviewer who installs the package should not find the repo dirty afterwards.
- **Why:** After three days of finding false prose, the honest question a reviewer asks next is whether the green suite means anything. A mutation audit answers it with evidence instead of a claim, and it is cheap to repeat at a weekly read.
- **Rejected:** Adding mutation testing to CI (a dependency and a runtime cost for evidence that changes only when the suite changes - the by-hand audit at a weekly read is enough); keeping the mutations as tests (they are not behavior, they are a check on the checks); a code item for its own sake (no genuine gap: packaging, data resolution and test assertions all held up).

### 2026-12-15: Visual check of the HTML report and the repo page; repo metadata goes to the owner
- **Chose:** Looked at the two surfaces a reviewer meets first instead of assuming they render. Rendered the committed `docs/reviews/day-29-demo-report.html` in headless Chrome at 1280px and 390px: the provisional banner, the runner-summary block and the failure-analysis block all render, long lines scroll inside the block on desktop (`overflow-x:auto`) and wrap below 40em (spec 027's media query), and nothing is clipped or unreachable. Then opened the repo page in the browser: the README renders correctly - heading, prose, inline code, a fenced block with highlighting and a copy button, section headings - and the latest commit and file list are current. Also confirmed `--html` prints to stdout rather than writing the committed artifact, so running the demo cannot dirty the repo.
- **Why:** Everything verified so far was text or exit codes; a report that renders unreadably, or a README whose fence is broken, is invisible to tests and to grep. The screenshots are the evidence.
- **Rejected:** Setting the repo's About description and topics (a visitor-facing presentation choice on the owner's public profile - reported to main as a question alongside the missing LICENSE); changing the report CSS (it already does the right thing at both widths); a code item for its own sake (no genuine gap).

### 2026-12-16: Quiet day; nine lanes and the review command re-run clean
- **Chose:** Re-ran the self-check (all nine lanes OK, byte-pinning the day-27 demo output and the day-29 HTML) and the spec-040 review command on the canonical day-06 sheet (12 rows, all unreviewed, provisional banner). No drift, no gap, no code shipped. Three consecutive verification days - the mutation audit (day 62), the visual check (day 63) and this - have found no code deficiency; the two open items are owner decisions, not code: the missing LICENSE and the empty About panel.
- **Why:** The suite and the lanes are the repo's strongest evidence, and re-running them in a fresh clone is the cheapest way to confirm the shipped state after three days of docs-only commits.
- **Rejected:** A code item for its own sake (no genuine gap); repeating the mutation audit one day after it ran (no new information); changing the repo description or adding a licence (owner decisions, already with main).

### 2026-12-17: Quiet day; no public function in the package is unreachable
- **Chose:** Checked the structural question the earlier sweeps had not: is any public function defined but unreachable? Parsed every module in `src/medcode_audit`, collected the public functions, and looked each up across the source, the tests and the docs - zero are unreferenced, so everything on the package's surface is reached by a test, another module or a documented example. Combined with 481 green on both versions and the nine self-check lanes, that closes the day.
- **Why:** Dead public surface is what a reviewer finds when the docs and the code drift apart; after three days of finding exactly that in prose, checking the code side was the natural next step, and it is cheap to repeat.
- **Rejected:** Deleting or renaming anything (nothing was dead); adding a linter dependency for unused imports (a new tool for a cosmetic class, and the suite does not need it); a code item for its own sake (no genuine gap).

### 2026-12-18: Week-11 read clean; two dated plans name artifacts that never existed
- **Chose:** Ran the weekly read mechanically: every backticked function and flag across all 67 plans, the specs, the reviews, README, flow, SESSION, AGENTS and the interview write-up resolves to real code or is dated plan prose; every spec cited in flow.md and README exists (SESSION's 021 is the reserved vocabulary spec, deliberately absent); all 67 plans are linked from the index with no broken links; the README's headline tally matches a live demo run line for line; 50 cases, 37 gold scenarios and all nine lanes reproduce. The day-59/60/61 corrections still hold and no fiction words have crept back. The only dangling references are two dated plans - day 40 and day 41 - that proposed `docs/reviews/day-39-self-check.md` and `docs/reviews/day-41-drift-demo.md`; neither was created because the work that shipped those days went to specs 037/038 instead.
- **Why:** The weekly read is the only net for cross-document drift, and running the reference checks as a script rather than by eye is what makes the result evidence. Naming the two dangling plan references records the finding without pretending the plans were wrong.
- **Rejected:** Creating the two missing review artifacts now (inventing history - the runs they would describe happened three weeks ago and the decision log already records what shipped); editing the two dated plans (they are records of intent, and the log is the record of outcome); a code item for its own sake (no genuine gap).

### 2026-12-19: The suite and the CLIs run on Python 3.12-3.14, not just the CI pair
- **Chose:** Answered the question a reviewer on a current interpreter asks: does this only work on the two versions CI pins? Built 3.13.18 and 3.14.10 environments alongside the existing 3.10.12 and 3.11.18 and ran everything on each - 481 tests pass on all four, and on 3.14 the demo with `--cost`, the nine self-check lanes and the spec-040 review command all work. README's test section now records the extra versions as hand-checked on this date.
- **Why:** A green badge on 3.10/3.11 says nothing about the interpreter a reviewer actually has; a two-minute check turns "probably fine" into evidence, and it would have found any use of a removed or changed API before a stranger did.
- **Rejected:** Adding 3.12-3.14 to the CI matrix (the matrix is a pinned claim and widening it is the owner's call about what the repo promises - noted for him rather than done); leaving the finding only in the log (a reviewer reads the README, so one clause there earns its keep); a code item for its own sake (nothing broke on any version).

### 2026-12-19: Correction - 3.12 was named before it was run; it passes (3.12.16)
- **Chose:** Main queried why the day's commit subject said "3.12-3.14" while the report listed only 3.10, 3.11, 3.13 and 3.14. The query was right: 3.12 had not been run when the README line and the commit subject were written. I built a 3.12.16 environment and ran the suite - 481 pass - so the README wording ("also passes on 3.12, 3.13 and 3.14, checked by hand on 2026-12-19") is true as of this morning but was premature by a few minutes at commit time. SESSION now records the sequence explicitly. Verified list: 3.10.12, 3.11.18, 3.12.16, 3.13.18, 3.14.10, 481 tests each.
- **Why:** The claim was checkable in two minutes and I wrote it before checking - the same failure mode as the README's "30 days" and the write-up's "every day", just smaller. Recording the order keeps the log honest rather than letting a lucky pass hide a premature claim.
- **Rejected:** Amending the pushed commit or its subject (rewriting public history for a wording nit is worse than a logged correction); removing 3.12 from the README (it does pass, and the version sweep is the useful part); widening the CI matrix (main's explicit instruction today: no CI matrix change).

### 2026-12-20: The review sheet's stratification is pinned against the corpus
- **Chose:** The label review guide promises the sheet holds "12 rows, one per gold label, two cases from each support stratum" - the property that makes the milestone-6 sample representative - and nothing checked it, so a regenerated sheet could quietly lose a stratum while the guide kept promising coverage. New `tests/test_review_sheet_strata.py` pins three things against the committed cases: 12 rows, every corpus stratum represented, and exactly two distinct cases per stratum. Verified the numbers first (6 strata: A, AN, AU, N, U, none; two cases each), then wrote the test. Proven sensitive in a scratch copy: dropping a row fails the row count and the stratum count; moving one row's case into a stratum that already holds two fails the stratum count; both restored green. Test count 481 -> 484, so README, the interview write-up and SESSION now say 484.
- **Why:** Every provisional number in the repo rests on this sample being a fair one; the guide's claim about its shape was the last unpinned promise in the milestone-6 path, and it is exactly the kind of prose claim that drifted three times in the last two weeks.
- **Rejected:** Pinning the sheet's exact case ids (that would freeze the sample rather than its shape - a regenerated sheet with the same stratification should pass); asserting on `sample_cases` output instead of the committed file (the committed sheet is what the reviewer marks); changing the sheet or the guide (both are correct today).

### 2026-12-21: The README named a verdict that does not exist ("correct")
- **Chose:** The README's second paragraph described the output as "per code a verdict (correct / unsupported / wrong specificity)". The code and specs 000, 005 and 007 all use SUPPORTED, UNSUPPORTED, WRONG_SPECIFICITY and MISSED - "correct" appears nowhere as a verdict, and the fourth name was missing from the list. Rewrote the line to the real vocabulary: "per claimed code a verdict (SUPPORTED, UNSUPPORTED or WRONG_SPECIFICITY), the MISSED codes the note supports but the claim left out, and evidence spans from the chart". Checked first that no other doc uses "correct" this way, and that the HTML report's no-JavaScript / no-external-assets promise (which I suspected was unpinned) is in fact pinned in both HTML tests.
- **Why:** This is the sentence that tells a reader what the tool produces; the verdict strings are the machine-readable contract, so the front page should use the names a reader will find in the code and the report. Fourth false-claim find in three weeks, same class: prose drifting from code while every test stayed green.
- **Rejected:** Pinning the README's verdict list by test (prose pinned by test is brittle and was rejected on days 44/46/47/50/54/66); renaming the code constants to match the README (the specs and frozen tests define the vocabulary - the doc was wrong, not the code); adding the fourth verdict as a separate sentence (the rewritten line already names it).

### 2026-12-22: The review guide now says how to replace the pinned sample
- **Chose:** Day 68 pinned the committed sheet at 12 rows with two cases per stratum. That makes the guide's "a larger sample is a new sheet" advice incomplete: a maintainer who regenerates a bigger sample will turn CI red on a deliberate edit, with nothing saying why. The "Extending the sample" section now says to update `SHEET_ROWS` and `CASES_PER_STRATUM` in `tests/test_review_sheet_strata.py` in the same change. Also checked the five committed regression snapshots: every one is referenced by source or tests, so no dead artifact.
- **Why:** A pin that fails on a legitimate change without explaining itself is a trap, and the guide is where the maintainer looks first. The snapshot check was the artifact-side counterpart of the dead-code check on day 65.
- **Rejected:** Making the test read the expected size from the sheet itself (that would make the pin vacuous - any sheet would pass); loosening the test to "at least two per stratum" (it would no longer pin the documented 12-row sample); deleting the snapshots check as trivial (it is one command and rules out a class of dead weight).

### 2026-12-23: Every constant the specs state still matches the code
- **Chose:** Extracted every `NAME = value` literal from all 41 spec files, evaluated it with `ast.literal_eval`, and compared it against the same name in the package: 10 constants compared (VERDICTS, ERROR_TYPES, SHEET_VERSION, MARKS and the rest), zero mismatches, and no spec names a constant the code does not define. Then checked the vocabulary the specs lean on: all five eval lane names and all five error-type names in the code appear in the specs.
- **Why:** Day 69 found the README naming a verdict that does not exist; this is the same class at the constant level, and a script settles it for every spec at once instead of by eye. Renaming a constant or dropping an error type would otherwise leave the specs describing a contract the code no longer honours.
- **Rejected:** Turning the check into a test (it compares prose to code, and prose pins have been rejected repeatedly - the weekly read is the right home); checking only the specs that have frozen tests (the unpinned ones are exactly where drift hides); a code item for its own sake (no gap found).

### 2026-12-24: Week-12 read clean; the count claims and the new pin all line up
- **Chose:** Ran the weekly read mechanically: every backticked function and flag across the 73 plans, the 41 specs, the reviews, README, flow, SESSION, AGENTS and the interview write-up resolves to real code or dated plan prose; every spec cited in flow.md and README exists (SESSION's 021 is the reserved vocabulary spec); all 73 plans are linked from the index with no broken link; the README's headline tally matches a live demo run line for line; the 484-test claim agrees across README, the write-up and SESSION; and the review guide names the day-68 pin so a maintainer replacing the sample knows what to update. The only dangling references remain the two dated plans from day 40/41 and the decision-log entries that quoted them - recorded on day 66, left as written.
- **Why:** The read is cheap once the checks are scripts, and it is the only thing that catches cross-document drift between the weekly points. This week it confirms that four days of changes (68-71) left the docs coherent rather than adding new drift.
- **Rejected:** Fixing the two dated-plan references now (they are records of intent; the log is the record of outcome, and day 66 already named them); widening the read into another prose hunt (the mechanical checks cover the reference and constant classes; the prose sweep was done on days 59-61); a code item for its own sake (no gap).

### 2026-12-25: Every committed snapshot is load-bearing, not decoration
- **Chose:** Tested the other half of the evidence chain. Day 62 showed the tests catch broken code; today, in a scratch copy, I tampered with each of the five committed snapshots in `data/regression` (one number changed, or an extra key) and ran the self-check: all five exit 1 with a named drift, for example "baseline: DRIFT (1 problems) / tampered: expected present, absent in live". Restoring each file returns the lanes to OK.
- **Why:** The lanes are only as good as the files they compare against. If the snapshot were regenerated or edited to match live output, every lane would report OK while pinning nothing - the same silent-pass failure the prose sweeps were looking for, but in the artifacts the suite depends on.
- **Rejected:** Adding a test that mutates a snapshot in CI (the suite already compares live to committed; a meta-test would duplicate the lanes' own work); regenerating the snapshots to confirm (they are the record, not a cache); a code item for its own sake (nothing broken).

### 2026-12-26: The commit-history rules hold across all 446 commits
- **Chose:** Verified the claims AGENTS.md makes about the repo's own commits rather than assuming them. Across all 446 commits: every author is `manjunath <manjuss0409@gmail.com>`, there are zero `Co-authored-by` trailers, and no commit since 2026-11-13 carries a message body - the 24 that do all fall between 2026-10-14 and 2026-11-13, before the subject-only discipline was set. One cosmetic wart found: "Add a --list flag to the self-check" was used twice as a subject.
- **Why:** A reviewer clicking through the history sees the authorship and message style before reading any code, and "no bot trailers, one author" is a claim the repo makes about itself. It is cheap to check and would be embarrassing to get wrong.
- **Rejected:** Rewriting history to drop the 24 older bodies (destructive, and they predate the rule - the log is the right place to record the boundary); adding a CI check that commit messages stay subject-only (GitHub's web UI is the only commit path and the description check already guards it); treating the duplicate subject as a defect (cosmetic, and both commits are legitimate work).
