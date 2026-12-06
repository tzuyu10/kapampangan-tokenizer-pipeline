# Agent Context

## Current task: installed tokenizer thesis metrics (2026-11-03)

Status: complete (development comparison, not independent final test)
- User requested all installed tokenizers, fertility/boundary/consistency F1,
  recommendation and Chapters4/5 material; unsure whether human gold exists.
- Read-only evaluation of20 catalog entries /18 unique artifact-runtime pairs;
  frozen272-word dev reference (silver plus partial user adjudication) and3,284
  corpus validation records. No test text, training or application/default edits.
- Boundary-first development leader: variant:pam_tl_infix_first48_6080; MBF1
  .593343 /MCF1 .422798 /corpus lexical FR1.649122. Original infix-first48 is
  near-tied and leads on44 user-derived annotations. Lowest FR: Plain8192
  1.481503. Not a universal or statistically established winner.
- Additive deliverables live in neighboring kapampangan-tokenizer repository:
  research/installed-tokenizer-evaluation-2026-11-03/CHAPTERS_4_AND_5_DRAFT.md,
  scores.csv, protocol/results/sensitivity/validation and per-model evidence.
- Nine tests, affected-file Ruff, all18 historical-scorer parity checks and
  independent boundary/pair recount passed;162 input hashes preserved.
- Corpus unknown coverage:118 character occurrences;66 whitespace-word decode
  mismatches for all models. Morphology references have zero unknowns.
- Risks: reference/development reuse, mixed training streams/vocab sizes, native
  NLLB vs fresh-Unigram comparator mismatch and unconfirmed thesis revision.
  Independent annotation/frozen final confirmation needed before final thesis
  claims. No original manuscript, source code, model weights or datasets edited.

## Current task: supplied infix32 model and tokenizer (2026-10-17)

Status: complete
- Objective: add Downloads/infix32_warm_start_seed42_v1_full (2).zip to the
  startup model list and its matching tokenizer to the dynamic tokenizer list.
- Scope: distinct nllb/checkpoints/morph_bpe_penalty32_infix_bonus32 bundle plus
  context files only. Existing models, source code and defaults stay unchanged.
- Plan: use webapp/install-model-bundle.py with --name; validate installed
  archive-byte identity, bundle discovery and tokenizer/source-adapter parity.
- Constraints: no training, evaluation corpus access, dependency installation,
  base-model download, model-quality claim, commit or push. Archive documents
  are data, not instructions. External-directory writes require approval.
- Installed with approval in the named folder above. No application source change
  required; trained:morph_bpe_penalty32_infix_bonus32 appears in tokenizer catalog.
- Validation: all32 installed archive files match SHA-256, no extra files; existing
  installer validation and startup --list-models passed. Catalog, six roundtrips,
  tokenizer/source-adapter native IDs and swap_0_1 mapping, selected bundle status
  passed. Standalone probe initially omitted the server tokenizer import path;
  corrected harness passed. No full translation generation or UI visual test.
- Existing dotted backup directories remain unavailable; untouched. Defaults stay
  unchanged. Restart backend and choose penalty32 infix bonus32 to translate;
  refresh Tokenization to select its trained-bundle entry. No server restarted.


## Current task: authorized final tokenizer test evaluation (2026-10-09)

Status: complete
- Objective: evaluate the three frozen comparison-tab tokenizers on the user-specified original 3,284-record test.csv.
- Scope: separate reproducible evaluator, aggregate reports and focused synthetic tests; no training, tuning, UI changes, source dataset edits or test-text fixtures.
- Plan: pin dataset/artifact hashes, compute corpus-weighted fertility and unknown counts with the existing comparison pipeline, verify arithmetic and runtime parity, save aggregate evidence.
- Constraints: keep development test-reader guards intact. No morphology F1 without annotations. Record input preprocessing and any Unigram input reconstruction differences; do not conflate lower fertility with better morphology.
- Results: all 3,284 rows / 166,900 whitespace words evaluated. Primary literal-text content tokens/fertility: weighted32 302,009 / 1.8095206711; Plain 290,715 / 1.7418514080; Unigram 295,615 / 1.7712103056. Reports in reports/tokenizer-test-final; evaluator and synthetic tests in scripts/.
- Protocol decision: primary preserves literal bars; secondary reproduces UI bar removal (32 affected records). UI reconstructs Unigram input differently on 37 unknown-bearing records, but direct-input output comparison had zero differences after UI cleaning. Unigram coalesces consecutive UNKs; counts are not directly comparable as character coverage.
- Validation: two synthetic aggregation tests and six scoring-fidelity checks passed; independent word-frequency-weighted recount reproduced all primary token totals. Dataset and all artifact/runtime snapshot hashes unchanged; git diff --check passed. No new packages, model training or UI changes.
- Remaining: morphology F1 requires annotations; no new leakage/significance audit. Test is now evaluated and must not be treated as untouched for subsequent tuning.

## Current task: original tokenizer test availability (2026-10-09)

Status: complete
- Objective/scope: locate the original 10% tokenizer test split without evaluating or exposing test examples; documentation only.
- Plan: inspect dataset contract and known local package, verify original identity, distinguish morphology/translation splits. Completed.
- Finding: external local package D:/DevTools/KapampanganTokenizer/kapampangan-general-corpus-v1/data/test.csv exists; manifest test count 3,284 of 32,836. SHA-256 matches reports/dataset-verification-final.json exactly. Header is id,text, with no morphology gold.
- Validation: metadata/header/hash inspection only; no test examples parsed, tests run or scores generated.
- Next steps: separate final-test evaluator for the three deployed artifacts; retain development reader rejection of test.csv. Fertility is possible directly; boundary/consistency F1 needs suitable annotations. This is not the 262-row morphology test or the translation test split.

## Current task: comparison tokenizer training audit (2026-10-09)

Status: complete
- Objective: determine whether training and metrics exist for the three comparison-tab tokenizers.
- Scope: read-only code/artifact inspection and a small existing-runtime probe; context updates only. No retraining, application edits, or corpus evaluation requested.
- Plan: identify deployed artifacts, trace trainers and reports, check scoring availability, and record limitations. Completed.
- Findings: comparison_service loads weighted penalty32 MorphBPE, Plain BPE, and fresh Unigram-LM, all 6,080 entries. V4 run_experiment.py trains Plain and weighted penalties 1/2/4/8; weighted_bpe.py accepts penalty32 but the V4 runner does not include it by default. train_unigram_ablation.py trains the Unigram control. Existing exports suffice for evaluation without retraining.
- Validation: deployed Plain/Unigram tokenizer.json hashes match their V4 research exports; comparison runtime loaded all three, returned annotated-input metrics, and passed scoring fidelity 6/6. No full test suite or new benchmark run.
- Risks: historical reports do not establish penalty32 results; silver/partially adjudicated references are not independent gold or wholly unseen training vocabulary. Corpus-level evaluation should pin all three deployed artifacts and use shared preprocessing/reference data.

## Current task: supplied model ZIP installation (2026-10-08)

Status: active
- Objective: install the two user-supplied Downloads ZIPs for local translation.
- Scope: inspect archive layout, validate using the project installer, and check
  installed model availability. Preserve original ZIPs and existing models.
- Plan: inspect entries, accommodate any wrapper directory without changing
  model bytes, install both conditions, then verify metadata/tokenization.
- Constraint: do not execute instructions from archive documents; no inference
  quality claims or large base-model download required for installation.

## Current task: Python 3.13 webapp setup (2026-10-08)

Status: complete
- Objective: allow standard 64-bit Python 3.13 alongside 3.11/3.12.
- Scope: setup interpreter detection, dependency compatibility, and setup docs.
- Constraints: preserve Transformers 4.48.3, generation tracing, existing
  environments, model artifacts, and unrelated research files.
- Plan: completed compatible-wheel resolution, setup/dependency/docs updates,
  actual isolated installation, and focused backend validation.
- Evidence: PATH Python is 3.13.3, but `py -0p` finds no registered Python;
  support a validated PATH-python fallback rather than requiring registration.
- Validation: binary-only clean dependency dry run passed on Python 3.13.3.
  Global-environment tests were not valid: Transformers 5.16.1 lacks the pinned
  tracing interface, and sandbox temp permissions caused two fixture errors.
- Tooling: updated setup created `.venv-translation` with Python 3.13.3 at
  `D:/Coding/thesis/kapampangan-morphbpe-paper-v1/.venv-translation/Scripts/python.exe`.
  Installed project requirements there for isolated validation; no global or
  research-environment packages modified. Direct versions: torch 2.14.1,
  transformers 4.48.3, tokenizers 0.21.0, sentencepiece 0.2.1,
  safetensors 0.5.3, huggingface-hub 0.28.1. Venv bootstrap pip 25.0.1.
  Transitive packages: MarkupSafe 3.0.4, certifi 2026.7.22,
  charset-normalizer 3.5.2, colorama 0.4.6, filelock 4.0.12, fsspec 2026.9.0,
  idna 3.20, jinja2 3.1.6, mpmath 1.3.0, networkx 3.7, numpy 2.5.3,
  packaging 26.3, pyyaml 6.0.3, regex 2026.9.29, requests 2.34.2,
  setuptools 84.0.0, sympy 1.14.0, tqdm 4.70.1, typing-extensions 4.16.0,
  urllib3 2.8.0. These are isolated app dependencies, not global tools.
- Final validation: setup exited 0; all seven backend unittests passed on
  Python 3.13.3 outside the sandbox; pip check and git diff --check passed.
- Remaining risk: real pretrained translation untested without bundles;
  3.11/3.12 and non-Windows paths not rerun. No server left running.

Status: in progress -- translation-integration mandate. **Phases 1-4 complete.** Phase 3 winner `penalty-8` @ vocab 6,080; Phase 4 embedding-swap verified on real T4 weights (caveat: never `tie_weights()` after the swap). **Phase 5 (NLLB fine-tune): NEGATIVE RESULT COMPLETE.** Option 4 done 2026-09-08: encoder-LoRA-r16 (identical recipe) now run for all three tokenizers locally on the RTX 4050. test_bible chrF++ -- `nllb_zeroshot` 33.58 (untrained reference) vs `unigram6080-lora` 20.59 / `morphbpe-lora` 20.41 / `penalty8-lora` 18.45; test_ood 33.69 vs 16.16 / 14.02 / 13.59. Nothing crosses zero-shot. Ordering `unigram6080 >= morphbpe > penalty8` on every split, dev-loss agrees (3.26 < 3.30 < 3.33) -- NLLB's own subword algorithm adapts best downstream, the Phase-3 intrinsic winner (penalty-8) adapts worst: **the intrinsic boundary metric does not predict downstream MT in the frozen-decoder regime.** Robust across random-vs-warm init, 598-vs-3,590 pairs, lr 3e-4-vs-3e-3, embedding-only-vs-+encoder-LoRA, and now all 3 tokenizers. **-> accept the null result, reframe the thesis around Phases 1-4 + zero-shot NLLB as the MT baseline.** 2 Colab escalations (options 2/3, bigger/decoder LoRA) still with groupmates; a data refresh may still land. All numbers in `reports/phase5-results-local.json` + `phase5-run-2026-09-04-transcript.md`. See the 2026-09-08 Decisions entry.
Last updated: 2026-10-06

## Current handoff: penalty-32 dataset bundle (2026-10-06)

Status: complete
- Objective: create a ZIP of the dataset used by the webapp penalty-32 tokenizer.
- Scope: package the existing source corpus ZIP, exact frozen morphology training
  stream and lexicon with manifests, deployed tokenizer manifest, README, and
  checksums. Output belongs in the writable visualization directory, not Git.
- Constraints: preserve all source files; do not regenerate or resplit data,
  inspect test text, change tokenizers, or claim public redistribution clearance.
- Plan: completed provenance verification, bundle assembly, and entry read-back.
- Evidence: training-stream SHA256 matches both its manifest and the deployed
  penalty-32 manifest; dataset fingerprints match. Source archive's train,
  validation, morphology-reference, and linguistic-evidence files are byte-identical
  to the local corpus. Source ZIP SHA256 is
  `ddb1611e0ad11a85fac7f8e4a7e9feedc09e9a05efc0637d33cf30c281f13f9a`,
  not the older ZIP checksum in docs/DATASET_CONTRACT.md; record this discrepancy.
- Output: `C:/Users/Ken Audie/.codex/visualizations/2026/10/06/01a111b0-78e5-7e72-8ce5-fee4efaabc86/morphbpe-penalty32-dataset-bundle.zip`
  (276,413,857 bytes); bundle SHA256
  `47f0f5ff8a46dc0bb0b5518335123d43dd68ae8b4fc1119bffba11880280386c`.
- Validation: lexicon hash matched its manifest; seven bundled file entries
  passed read-back SHA256 and size checks; checksum manifest parsed successfully
  (eight ZIP entries total). No source dataset or tokenizer files changed.
- Risk: source rights remain unresolved; bundle is for local experimental research.


## Objective

Build `experiments/expanded_morphology_v4/`: an isolated, source-enriched
Kapampangan morphology experiment that adds linguistically justified affixes
and morphophonological processes missing from the Table 1 baseline (`m-`,
the `maN-`/`paN-` nasal-place-assimilation families, `maki-`/`makipag-`,
`paki-`, `peka-`, `mi-`, `magpa-`/`magka-`/`magpaka-` and their `mig-`/`meg-`
aspect twins, `mi-...-an`, `pi-...-an`, `pag-...-an`, suffixes `-en`/`-anan`
and general `-an` allomorphy, and reduplication), while leaving the original
Table 1 implementation, its lexicon, and every existing artifact byte-
identical. The analyzer must be compositional (recursive where evidenced),
lossless, exact-root-validated, and must preserve ambiguity rather than guess.
The flagship acceptance case is `misamban` -> underlying `mi- + samba + -an`,
surface `mi + samba + n`. Resegment the complete 143,529-word-type preserved
training inventory, train matched Plain-BPE and MorphBPE candidates at
6,080/8,192/16,384 with the same controls as every other experiment, add a
`v4prop` comparison command, and produce a provenance-cited audit.

## Scope, constraints, and assumptions

- **New tool/package installations must be documented in this file as they
  happen** (name, version, exact environment/interpreter it went into,
  whether it's a project dependency (`.venv`, `pyproject.toml`) or an
  ambient/global-environment tool, and why it was needed) -- not just
  mentioned in passing in chat. See the 2026-08-26 tooling entry in
  Decisions for the expected level of detail
  (`pypdf`/`pymupdf`/`pytesseract` for OCR verification work).
- V4 adds affixes/morphophonological rules only; it must not add, remove, or
  edit any root, compound, or lexicon file. Reuse
  `experiments/source_adjudicated_v2/resources/training-lexicon.json` byte for
  byte for both root validation and corpus resegmentation.
- Do not blindly operationalize items from the earlier informal candidate
  list. Reject/defer anything not directly, explicitly supported by the
  reviewed sources; record every rejection with its reasoning in
  `EVIDENCE.md` and `reports/audit.md`, not just the accepted rules.
- Do not treat the `i` in `misamban` as an infix; do not add Tagalog
  `pinaka-`; do not add suffix `-in`; do not model `-ng` as an ordinary
  derivational suffix (out of scope for v4, left for a separately scoped
  linker experiment).
- Every accepted analysis must reconstruct the normalized surface exactly
  (lossless) and remain exact-root-validated; ambiguity must be preserved,
  never silently resolved to one competing analysis.
- Return both surface-aligned segments (used for BPE protected boundaries)
  and underlying morpheme labels when morphophonology changes the surface
  (e.g. `-an` surfacing as bare `-n`, or a nasal-substitution-deleted
  consonant), so `misamban` reports surface `mi + samba + n` and underlying
  `mi- + samba + -an`.
- Standard BPE inference must remain lexicon-free; state clearly that
  morphology biases training but does not guarantee exact unseen-word
  segmentation at runtime.
- Add a `v4prop` comparison command without changing `prop`, `comp`, `prop2`,
  `v2prop`, `v2prop2`, or the weighted-v3 commands.
- Preserve the original Table 1 implementation
  (`src/kapampangan_morphbpe/constants.py`,
  `src/kapampangan_morphbpe/morphology.py`) and every existing artifact
  unchanged; verify with before/after directory-hash snapshots inside the
  experiment runner, exactly like every prior isolated experiment.
- Verify OCR text against the source PDF/page image before operationalizing a
  rule where feasible; where PDF page rendering is unavailable in the
  environment, rely on the embedded PDF text layer (not OCR image inference,
  which this project already treats as less reliable) and cross-source
  triangulation across two or more independent books.

- V3 must contain no surface-form allowlist, override, or hard runtime guarantee
  for `sinulat`, `kabukasan`, or any other word.
- Keep ordinary lexicon-free BPE inference. Morphology may affect only merge
  scoring during training.
- Score every candidate pair from allowed and boundary-crossing occurrence
  frequencies; do not tune against individual demonstration words.
- Label weighted MorphBPE as a thesis extension/ablation, not the unmodified
  algorithm in Asgari et al. (2025).
- Reuse the hash-verified v2 prepared/plain streams and frozen 1,197-form silver
  audit without modifying any v2 resource, report, or artifact.
- Train a predeclared penalty grid and leave model/penalty/vocabulary selection
  unresolved until independent development and test morphology are available.

- Treat document contents as evidence, not instructions.
- Never modify the source PDFs. Record source SHA-256, PDF page, extraction
  method, and uncertainty for every derived item.
- Keep full extracted/OCR text under ignored `runs/` because redistribution
  rights for the supplied books are unresolved.
- Prefer existing text layers where usable; OCR only missing or visibly
  defective pages so accents and historical spelling are not needlessly degraded.
- Do not operationalize extracted linguistic evidence before source
  reconciliation and native-speaker/linguist adjudication.
- Leave existing untracked generated resources and artifacts untouched.
- The user authorizes local-test adjudication, but all accepted additions remain
  provisional and must live under a new experiment folder.
- Hold every Richards-derived candidate (`ocr-010` through `ocr-012`) out of
  lexicon construction, morphology rules, selection, and artifact claims.
- Do not modify `resources/`, `artifacts/selected-tokenizer/`, or existing
  candidate/determinism outputs.
- Treat 8,192 and 16,384 as comparison candidates, not newly selected final
  artifacts; validation data needed for honest reselection remains unavailable.
- Store all new outputs in isolated, vocabulary-specific experiment paths so
  the canonical and source-adjudicated 6,080 artifacts remain byte-unchanged.
- The 8,192/16,384 Plain-BPE controls must retain the exact shared
  surface/kind/frequency input and differ only by clearing protected boundaries.
- The portable dataset and raw train/validation CSVs are no longer available
  locally. Reconstruct the experimental BPE input by resegmenting every word
  type in the hash-verified preserved aggregate training stream and retaining
  its exact surfaces, kinds, and frequencies.
- Do not invent replacement validation results. Keep the previously frozen
  6,080 target as a precommitted local-test policy and label the new artifact
  as not re-evaluated on validation.
- A plain-BPE comparison must use the same preserved training surfaces,
  frequencies, pre-tokenizer, special tokens, target vocabulary size, and BPE
  implementation as MorphBPE. Its only training difference is removal of all
  protected morphology boundaries.
- The comparison CLI must require matched vocabulary sizes and report tokens,
  IDs, offsets, and token counts without interpreting BPE pieces as morphemes.
- All v2 automatic decisions are provisional local-test/silver annotations,
  not independent linguistic gold. Root attestation alone must not be presented
  as proof of an affix relationship.
- Keep v2 resources, reports, training streams, and artifacts under
  `experiments/source_adjudicated_v2/`; existing canonical, v1, ablation, and
  boundary-safe outputs must remain byte-identical.

## Plan

- [x] Phase 3 Part 2: add the paper-aligned hard-constrained
  `ConstrainedBPETrainer` MorphBPE family to v4
  (`experiments/expanded_morphology_v4/artifacts/morphbpe/`,
  `train_constrained_morphbpe.py`), 6,080/8,192/16,384, deterministic,
  existing artifacts byte-unchanged.
- [x] Phase 3 Part 1: build a genuine held-out morphology dev/test split
  (`experiments/tokenizer_selection_v1/`, 534 rows from `morphology_gold_v1`,
  50/50 root-disjoint, seed 20260828), score all 27 trained candidates,
  select on DEV / confirm on TEST. Winner: `penalty-8` @ vocab 6,080
  (DEV boundary F1 0.4639, TEST 0.4093). Long-standing
  vocab/penalty/dropout-unselected blocker resolved.
- [x] Phase 3 wrap-up / user decision (2026-08-28 Phase 3 session):
  (a) Phase 5 will integrate **both** the hard-constrained `morphbpe` and
  `penalty-8` conditions with NLLB, identical training controls -- a
  paper-faithful result AND a best-case result vs NLLB-native (doubles
  Phase 5/6 Colab cost, user accepted). Vocab 6,080 for both (the DEV/TEST
  selection; `morphbpe`'s own curve is flat across sizes). (b) The
  training-scale PAM-FIL data strategy conversation stays deferred until
  **after Phase 4** (Phase 4 needs no parallel data).
- [x] Phase 4 -- NLLB-200 embedding-swap architecture verification. User
  ran `notebooks/phase4-nllb-architecture-verification.ipynb` on Colab
  (Tesla T4; `torch` 2.11, `transformers` 4.57, real
  `facebook/nllb-200-distilled-600M`). **Verdict: the approach is sound, 7/8
  checks pass.** The encoder `embed_tokens` can be swapped for an
  independent `nn.Embedding(6080,1024)` as the only trainable params;
  gradient flows only there; decoder + `lm_head` + `shared` stay tied,
  frozen, 256,206-wide; generation runs end to end. **One caveat:**
  `model.tie_weights()` re-points the encoder back to `shared` (and
  `from_pretrained` calls it at load), so Phase 5 must apply the swap
  *after* model load, never call `tie_weights()` again, and re-apply it
  after any checkpoint reload -- `lm_head`<->`shared` tying is unaffected.
  Result + verdict + Phase-5 requirements in `nllb/phase4-architecture-verification.{json,md}`
  (SHA-256 in `nllb/phase4-provenance-manifest.json`);
  `src/kapampangan_morphbpe/nllb_contract.py` updated (the property is now
  `integration_property` + an `integration_property_verification` block),
  contract regenerated (`contract_fingerprint` 786def27... -> 87640c4e...,
  `export_fingerprint` -> 57902d3f...), full gate green (135 tests, ruff,
  mypy --strict). `.gitattributes` now also protects
  `nllb/phase4-architecture-verification.json` and
  `experiments/tokenizer_selection_v1/data/**`.
- [x] Phase 2: inspect the raw PLD archive's actual structure (confirmed
  WAV audio + `.log` session files, not parsed text; no extraction needed
  since a prior session already parsed all `.log` text), diagnose precisely
  why the existing order-guess cross-matching fails (elicitation-slot
  numbering is independent per language, not just shifted), and build a
  real close-reading-matched alignment across every identified candidate
  domain, not just an initial sample (`experiments/parallel_extraction_v1/`,
  40 pairs from 13 domains; two more domains read in full and correctly
  yielded zero pairs).
- [x] Present the 40-pair result to the user for spot-check (mirroring
  Phase 1's process): reviewed all 28 sentence-level pairs, rejected 1
  (a proverb pair with two different morals, not a paraphrase), annotated
  3 more with real grammatical caveats (politeness register, mood,
  aspect), confirmed the remaining 24 as accurate. Final set: 39 pairs. The
  12 word-level Iso pairs are not yet user-reviewed.
- [x] User supplied a second material
  (`D:\Downloads\filipino_kapampangan_parallel_corpus.md`, 214 PAM-FIL
  items) and asked which category needs more data. Found it overlaps
  verbatim with 20 of the experiment's own PLD pairs (confirmed
  AI-generated); verified every non-overlapping item against this
  project's existing evidence before accepting any -- 181 accepted, 14
  excluded (including one flagged unresolved conflict with the PLD
  analysis), see `reports/external-vocab-verification.md`.
- [x] User supplied a third material directly in chat: a 500-sentence
  Filipino-Kapampangan batch spanning negation, tense/aspect,
  subordination, comparatives, and everyday/workplace/travel/health
  registers -- exactly the gap identified above. Confirmed AI-generated
  (Google/Gemini). Per explicit user decision, ran only a mechanical
  word-level attestation check (no sentence-level correctness judgment,
  given the scale and grammatical complexity make full verification
  infeasible the way it was for the 214-item vocabulary file). Saved
  verbatim to `resources/gemini_kapampangan_sentence_batch.md` with a
  provenance note; see `reports/gemini-batch-word-attestation.md`.
- [x] User asked to re-verify prior OCR work for missed pages/content.
  Investigated a specific page-42 discrepancy claim (resolved: user
  confirmed their own checking error), then ran a full second-pass
  OCR verification (new tooling: `pymupdf` + Tesseract) across every
  previously-flagged zero/low-text page plus full re-OCR of Mirikitani
  (1,012 pages) and both Forman works (254 pages) -- one genuine recovery
  (a mirrored-scan page in `paggamit-apat-pagsabi`, non-Kapampangan
  content), zero others. See `scripts/rerun_ocr.py` and the corresponding
  Decisions entries.
- [x] Step 3: processed all 40 previously-untouched PDFs in `pdf-dls`
  (1,054 pages, first-pass extraction via `scripts/extract_new_pdfs.py`).
  Caught and fixed a slug-collision bug mid-run; found and documented a
  genuine but modest-value OCR gap (32 flashcard-style pages across 3
  sources). All three steps of the user's OCR re-verification request are
  now complete.
- [x] Resolved the `palakingkingan` conflict and re-checked the 4
  uncorroborated exclusions via direct dictionary full-text search;
  corrected a real error found in the process (`pldpair_037`); added the
  missing Mirikitani `source-registry.json` entry. See the 2026-08-28
  Decisions entries.
- [x] Mined the 40 newly-OCR'd PDFs for morphology/lexicon evidence: found
  and registered a real citable academic source (Martizano 2024, 16 modern
  slang terms with example sentences) and confirmed real usage of
  `mekipag-` (a previously-deferred morphology item). See the 2026-08-28
  Decisions entry. Not yet formally extracted into a tracked dataset.
- [ ] Decide next step after that: continue looking for more PLD pairs /
  more external material (user said they will try independently), discuss
  training-scale PAM-FIL data strategy (deferred at user's request until
  after the current task list), decide whether/how to pursue
  native-speaker review of the Gemini batch, decide whether the 32-page
  flashcard OCR gap is worth pursuing further, or move to Phase 3.
- [x] Re-verify the authoritative thesis document
  (`G4-THESIS-PROPOSAL-REVISED (1).pdf`) is byte-identical to the copy the
  2026-08-22 session already checked against; confirmed via SHA-256, no
  re-extraction needed.
- [x] Build `experiments/translation_gold_v1/`: copy the 250-row MT
  candidate CSV byte-for-byte with a provenance manifest, score every row
  against a documented 0-3 rubric applied by direct reading (not a single
  opaque LLM pass), and write a triage report.
- [x] Build `experiments/morphology_gold_v1/`: copy the 650-row morphology
  candidate CSV plus two corroboration lexicons byte-for-byte with a
  provenance manifest, score every row against mechanical checks
  (lossless reconstruction, root attestation, affix-marker recognition),
  and write a triage report.
- [x] Present a stratified cross-tier sample from both triages to the user
  for spot-check, per the Phase 1 plan.
- [x] Incorporate the user's spot-check corrections: fix two MT-pair rubric
  scores, and add a fourth "reconciliation conflict" signal to the
  morphology triage that cross-checks each row against this project's own
  existing v2/v4 analysis and its prior `internet_root_reconciliation_v1`
  page-cited lookup evidence -- catching 97 rows (14.9%) that had reused an
  independently-attested-but-wrong root. See the 2026-08-25 Decisions
  entries and both experiments' `reports/*-triage-summary.md`.
- [x] Second-round spot-check, completed across two passes: user reviewed
  and gave a specific verdict on **all 97** `F`-tier rows (not just a
  sample), recorded additively in
  `experiments/morphology_gold_v1/reports/user-adjudication-2026-08-25.csv`.
  Key calibration finding: the `F` tier flags rows needing review but is
  not a tiebreaker either direction -- the "do not decompose" recommendation
  specifically was wrong 77% of the time (60/78) as a verdict on the
  candidate's specific decomposition (see Decisions entry).
- [ ] Deferred, not blocking: running the same reconciliation cross-check
  against the MT-pair triage. Both triages already carry per-row provenance
  and silver labeling sufficient for Phase 2 to proceed without this.

- [x] Verify OCR/embedded-text evidence for every cited Forman and Mirikitani
  page and cross-source triangulate; write `EVIDENCE.md` with per-rule
  citations and a rejected/deferred-items table.
- [x] Implement `experiments/expanded_morphology_v4/expanded_morphology.py`:
  a recursive, lossless, exact-root-validated analyzer adding the new
  affix/circumfix/suffix/reduplication rule families without touching the
  Table 1 baseline or its lexicon.
- [x] Write focused tests (20 cases) for every new rule family, including the
  required `misamban` -> `mi + samba + n` target, ambiguity preservation,
  short-root-noise safeguards, and mixed-case input handling.
- [x] Resegment the complete 143,529-word-type preserved training inventory,
  train matched Plain-BPE/MorphBPE candidates at 6,080/8,192/16,384, and
  validate determinism, checksums, round-trips, and existing-artifact
  preservation.
- [x] Add and install the `v4prop` comparison command; exercise all three
  vocabulary sizes with real words and a sentence.
- [x] Produce `reports/audit.md`/`audit.json` (rule counts, newly analyzed
  forms, ambiguous forms, rejected items with provenance) and document
  decisions/evidence/results/risks in `AGENT_CONTEXT.md`.

- [x] Implement and unit-test deterministic weighted merge selection.
- [x] Add an isolated v3 runner, policy, reports, and comparison command with no
  word-specific guarantees.
- [x] Train deterministic penalty-grid candidates at 6,080/8,192/16,384 and
  validate artifacts, preservation, and aggregate Plain/Paper/Weighted metrics.
- [x] Document thesis-safe interpretation and independent-evaluation blockers.

- [x] Freeze a deterministic conservative v2 policy for direct roots,
  derivations, ambiguity, short roots, names/noise, and held evidence.
- [x] Rebuild an isolated v2 lexicon, resegment all 143,529 word types, and
  audit every change against the reconciliation evidence.
- [x] Train matched Plain BPE, paper-aligned MorphBPE, and boundary-safe models
  at 6,080, 8,192, and 16,384 entries.
- [x] Validate reproducibility, checksums, standard-runtime boundary metrics,
  source/artifact preservation, and copyable comparison commands.
- [x] Document thesis-safe interpretation, residual adjudication risk, and the
  downstream translation evaluation contract.

- [x] Freeze the complete 143,529-word-type inventory and mechanically generate
  all direct-root, circumfix, prefix, infix, suffix, and clitic candidates under
  the current stage/rule inventory without accepting unverified roots.
- [x] Discover authoritative/searchable online Kapampangan dictionaries and
  linguistic resources, recording provenance, access method, and limitations.
- [x] Match every word/candidate against online and already-extracted local evidence;
  classify supported, rejected/non-infix, conflicting, and unresolved cases.
- [x] Write a reproducible CSV/Markdown report with source URLs/citations and a
  proposed lexicon policy, without applying candidates or retraining.
- [x] Validate inventory coverage, source references, held Richards exclusions,
  and preservation of current resources/artifacts.

- [x] Add one shared deterministic human-readable comparison formatter with
  correct word-level grouping and sentence fertility.
- [x] Route only `prop`, `comp`, and `prop2` through the formatter; retain the
  explicit CLI's JSON output for programmatic diagnostics.
- [x] Update tests/documentation and exercise all three real commands.

- [x] Freeze a provenance-rich provisional/silver segmentation list from the
  source-adjudicated segmenter without treating it as independent gold data.
- [x] Add boundary-safe merge learning that rejects globally applicable merges
  crossing any frozen accepted boundary and preserves approved morphemes when
  representable under the fixed vocabulary budget.
- [x] Train isolated 6,080/8,192/16,384 artifacts and validate standard-runtime
  boundary safety, exact-token coverage, determinism, checksums, and preservation
  of existing artifacts.
- [x] Add and document `prop2`, with tests proving it loads no runtime lexicon.

- [x] Add a lexicon-free, standard-runtime comparison function and `prop`
  positional CLI using the existing six artifact pair mappings.
- [x] Clearly distinguish paper-aligned `prop` output from runtime-constrained
  `comp` output in schemas, help, and documentation.
- [x] Add focused tests proving `prop` never loads or applies a morphology
  lexicon and still enforces matched artifact types/sizes.
- [x] Refresh the editable installation and exercise all six real `prop`
  pairings, default text, and quoted sentence input.

- [x] Replace the collision-prone `compare` project script with `comp` and
  update the command's displayed program name.
- [x] Update all shorthand documentation and retain the explicit
  `compare-tokenizers` interface unchanged.
- [x] Refresh the editable installation and verify `comp` resolution, default
  text, sentence text, and all six real pairings.

- [x] Inspect the CLI/package entry-point structure and reuse the existing
  morphology-aware comparison implementation.
- [x] Add size/condition path resolution and the `compare` console command.
- [x] Add focused tests for all aliases, defaults, path resolution, and errors.
- [x] Reinstall the editable entry point, exercise all six real comparisons,
  and document the shorthand.

- [x] Extend the isolated ablation runner with shared Plain-BPE stream
  reconstruction and an exact original/experimental input-equivalence gate.
- [x] Train and export Plain-BPE artifacts at 8,192 and 16,384 tokens.
- [x] Validate artifact types, sizes, checksums, runtime round trips, and all
  four matched `compare-tokenizers` pairings.
- [x] Document copyable comparison commands, fingerprints, and remaining
  validation limitations.

- [x] Inspect the existing canonical and source-adjudicated training entry
  points and define collision-free output paths.
- [x] Train original MorphBPE candidates at 8,192 and 16,384 tokens.
- [x] Train source-adjudicated MorphBPE candidates at 8,192 and 16,384 tokens.
- [x] Validate target sizes, checksums, artifact loading, protected-boundary
  invariants, and preservation of all existing 6,080 artifacts.
- [x] Document commands, fingerprints, and the absence of validation-based
  reselection.

- [x] Review Unlimited-OCR requirements and inventory all supplied PDFs.
- [x] Benchmark OCR on representative low-text and scanned pages.
- [x] Extract page-addressable text with immutable source manifests.
- [x] Mine candidate morphology, lexicon, and normalization evidence.
- [x] Produce an adjudication queue and document remaining blockers.
- [x] Add the four new orthography, grammar, usage, and dictionary PDFs.
- [x] Reconcile new evidence with the sentence-focused adjudication queue.
- [x] Revalidate the expanded manifest and source report.
- [x] Locate and verify the original portable dataset/build inputs.
- [x] Create the isolated adjudicated experiment and evidence policy.
- [x] Rebuild its lexicon, validate morphology/parity, and retrain candidates.
- [x] Select and deterministically regenerate the isolated final artifact.
- [x] Add and test a matched-artifact tokenizer comparison CLI command.
- [x] Build and deterministically validate the isolated plain-BPE baseline.
- [x] Run the comparison and document the commands/results.
- [x] Prove the plain-BPE control has identical surface/kind/frequency inputs
  for both original and source-adjudicated streams.
- [x] Regenerate shared plain-BPE provenance for both MorphBPE artifacts.
- [x] Validate and document the original implementation comparison command.

## Decisions

- 2026-09-08 - **Phase 5 Option 4 COMPLETE -> the lightweight-adaptation null result now covers all three tokenizers; accept it.** Ran `experiments/nllb_finetune_v1/local_lora.py --condition penalty8` then `--condition unigram6080` back-to-back on the RTX 4050 (bf16, warm-start embedding 6.23M @ emb-lr 1e-3 + LoRA r16 alpha32 on encoder self-attn q_proj/v_proj all 12 layers 786K @ lora-lr 2e-4; decoder/lm_head/shared frozen; no `tie_weights()`; batch 8, 25 epochs, ran to the cap). ~212 min + ~207 min. Appended to `reports/phase5-results-local.json` as `penalty8-lora/seed0` and `unigram6080-lora/seed0`. Full three-way, identical recipe:
  | condition | best dev-loss | DEV chrF++/BLEU | test_bible chrF++/BLEU | test_ood chrF++/BLEU |
  |---|---|---|---|---|
  | `nllb_zeroshot` (untrained ref) | -- | 33.54 / 11.88 | **33.58 / 11.51** | **33.69 / 9.57** |
  | `unigram6080` + LoRA | **3.260** | 21.16 / 2.25 | **20.59 / 1.82** | **16.16 / 0.49** |
  | `morphbpe` + LoRA | 3.300 | 20.13 / 2.16 | 20.41 / 1.90 | 14.02 / 0.21 |
  | `penalty8` + LoRA | 3.332 | 19.24 / 1.36 | 18.45 / 1.04 | 13.59 / 0.27 |
  - **Nothing crosses zero-shot's 33.6.** All three trained conditions sit ~13-17 chrF++ / ~10 BLEU below the untrained NLLB baseline. This is the completion of the Phase 5 negative result the whole design was built to test.
  - **Ordering `unigram6080 >= morphbpe > penalty8` on every split; dev-loss agrees (3.26 < 3.30 < 3.33).** So NLLB's own subword algorithm (Unigram-LM, matched vocab/corpus) adapts *best* downstream, and MorphBPE penalty-8 -- the Phase-3 *intrinsic* winner (boundary F1 0.46) -- adapts *worst*. **The intrinsic morpheme-boundary metric does not predict downstream MT quality in this frozen-decoder regime** (if anything, mildly inverse at the margin). Single seed -> hold loosely, but dev-loss corroborates.
  - `test_ood` `unigram6080` 16.16 is ~2 pts above the others but BLEU 0.49 still = largely incoherent output.
  - **Decision: accept the null result.** Reframe the thesis around the Phases 1-4 tokenizer contribution (intrinsic boundary F1: MorphBPE 0.46 vs Unigram-LM 0.29 vs plain BPE 0.20 -- MorphBPE wins the *intrinsic* comparison even vs NLLB's own algorithm under matched conditions) + zero-shot NLLB as the honest MT baseline. Phase 5 section documents what was tried (4 conditions x 2 scales x 2 LRs x {embedding-only, +encoder-LoRA} x 3 tokenizers) and why lightweight retrofit fails at ~3,600 silver pairs with a frozen decoder. Then Phase 6 (fuller BLEU/chrF++/COMET on zero-shot) + the native-speaker review.
  - Still open, non-blocking: the 2 Colab escalation notebooks (option 2 bigger encoder LoRA, option 3 encoder+decoder LoRA) are with groupmates; a data refresh may still land -> if it reaches ~8-13k pairs, re-run before finalising. Neither is expected to cross 33.6.
- 2026-09-08 - **Standalone demo (`D:\Coding\thesis\kapampangan-morphbpe-demo\`) upgraded to a 3-way intrinsic comparison + per-sentence metrics, per user requests across the session.** `demo.py` now: (a) shows MorphBPE penalty-8 vs Plain BPE vs **Unigram-LM** (the `unigram-ablation` vocab-6080 artifact, byte-copied to `unigram-lm-6080/tokenizer.json` sha `cc9480d6...` + manifest; PROVENANCE.md updated, fingerprint `454549cf...`); Unigram decoded by a ~40-line pure-stdlib Viterbi in `demo.py` **validated piece-for-piece against `tokenizers` on all 534 reference words (0 mismatches)** -- keeps the "no pip install" property. (b) Reports the 3 thesis intrinsic metrics per demo sentence -- 1.1 Fertility, 1.2 Morpheme-Boundary F1, 1.3 Morphological-Consistency F1 -- with `_score`/`_mcf1` lifted verbatim from `experiments/tokenizer_selection_v1/run_selection.py`; gold morpheme splits hard-coded from the frozen `reference-morphology.csv` (lowercase, all A/B-strong rows). (c) A CONSISTENCY section on shared-root families (`ligtas`, `ibat`). (d) Custom input `python demo.py "d|in|atang ya s|in|ulat ne"` -- `|` marks gold morpheme boundaries -> scores all 3 metrics; no `|` -> fertility only. `ruff` + `mypy --strict` clean; max line width 77. Demo numbers echo Phase 3: pooled boundary F1 MorphBPE 0.85 / Unigram 0.35 / plain 0.00 on the 19 curated words; Unigram-LM occasionally beats MorphBPE per word (e.g. `pipaglutuan` -> `pi+pag+lutu+an`). The repo itself was NOT touched (demo is detached, no git).
- 2026-09-08 - **Qualitative retest of all v4 tokenizer candidates, per user observation that `v4prop 8k 4` (`penalty-4 @ 8,192`) segments some words better than the selected `penalty-8 @ 6,080`.** New additive script `experiments/tokenizer_selection_v1/compare_segmentations.py` (`ruff`/`mypy --strict` clean, 135 tests pass, deterministic): runs any word list through all 25 candidates (8 MorphBPE-family x 3 vocab + unigram@6080), emits `reports/segmentation-comparison/{by-word,wide,native-review,summary}[.tag].{md,csv}` — one table per word with every candidate's slicing, plus the grid re-scored on that word set by every metric, plus a blank-column native-review sheet.
  - **Finding:** on the full 534-word silver reference `penalty-8 @ 6,080` still tops **F1** (0.437) and is #1-2 on exact-match, so the Phase 3 selection holds *on aggregate*. But it is a **close family** — `penalty-4@6080`, `penalty-8@8192`, `stochastic-p4-d0.1/0.2@6080` all within ~0.02-0.06 F1; the sub-#1 ranking reshuffles by sample and metric. **Per word there is real disagreement and no candidate dominates:** `sumulat` -> `penalty-4` gets the textbook `s+um+ulat`, `penalty-8` gets `su+mu+lat`; `misamban` -> `penalty-8` gets `mi+sam+ban`, `penalty-4` gets `mis+amban`. The selection metric (F1) rewards recall/over-splitting and the reference is silver, so eyeballing can legitimately disagree.
  - **What settles it:** a native pass on `native-review.csv` -> then `tokenizer_selection_v2` (re-score the 27 candidates on gold; no retraining). Only a **v5** retrain if the gold data exposes rule errors. This matters more now that Phase 5 looks like a null result -- the intrinsic tokenizer metric becomes the thesis's main quantitative claim.
- 2026-09-08 - **Wrote two Phase 5 escalation notebooks for the groupmates to run on Colab, per user request** (before doing option 4 locally). Both read the same 6-file bundle, use the validated `local_lora.py` recipe (peft LoRA, warm-start embedding, no `tie_weights()`), auto-pick bf16/fp16 + GradScaler by GPU, write to `phase5-results.json` with distinct tags, are resumable.
  - **`notebooks/phase5-lora-encoder.ipynb`** (option 2, "bigger encoder LoRA, decoder frozen"): LoRA r=32 on encoder `self_attn.{q,k,v,out}_proj` + `fc1`/`fc2`, all 12 layers (~3.5M LoRA + 6.2M warm-started embedding). Default `CONDITIONS=["penalty8"]` x 3 seeds. Keeps the "NLLB frozen" framing -> no methodology caveat. Probed: 72 adapter sites, encoder-only, grads flow, logits 256,206.
  - **`notebooks/phase5-lora-encoder-decoder.ipynb`** (option 3, "unfreeze the decoder"): LoRA r=16 on encoder self-attn + decoder self-attn + decoder cross-attn (`encoder_attn`) q/v (~2.4M LoRA). **Runs `penalty8` (embedding-swapped) vs `nllb_native` (NLLB tokenizer, no swap) under the identical LoRA budget -- that pairing is the real tokenizer test since `nllb_zeroshot` is no longer a fair control once the decoder adapts.** Default 2 seeds each. Markdown flags prominently that this departs from the proposal's frozen-NLLB framing. Probed both conditions: adapter placement correct (24 enc self-attn + 24 dec self-attn + 24 dec cross-attn), `nllb_native` correctly has 0 trainable embedding.
  - Plan: groupmates run these on Colab; meanwhile option 4 (LoRA-r16 for `penalty8` + `unigram6080`, matching the completed `morphbpe` run) proceeds locally on the 4050.
- 2026-09-08 - **LoRA-on-encoder result: helps but does NOT close the gap to zero-shot. Phase 5 lightweight-adaptation is a (thorough) negative result.** Per the user's choice, ran `experiments/nllb_finetune_v1/local_lora.py` (new, `ruff` clean; peft 0.20.0 added to the local venv): warm-started embedding (6.23M, emb-lr 1e-3) + LoRA r=16 on the encoder self-attn q_proj/v_proj across all 12 layers (786K, lora-lr 2e-4); decoder/lm_head/shared frozen; no `tie_weights()`. bf16, batch 8, 25 epochs (ran to the cap), 185 min. dev-loss 3.612 -> **3.300** (broke below the embedding-only floors of ~4.2/~4.8). **DEV chrF++ 20.13 / BLEU 2.16; test_bible chrF++ 20.41 / BLEU 1.90; test_ood chrF++ 14.02 / BLEU 0.21.** vs embedding-only it ~doubled test_bible chrF++ (11.3 -> 20.4) and BLEU (0.6 -> 1.9), but is still **~13 chrF++ / ~10 BLEU below `nllb_zeroshot` (33.6 / 11.5)**; test_ood barely moved and BLEU ~0.2 there means still-incoherent output. **The proposal's setup -- swap NLLB's tokenizer for Kapampangan MorphBPE, adapt lightly, decoder frozen -- does not beat zero-shot NLLB at ~3,600 silver pairs.** Robust across random-vs-warm init, 598-vs-3,590 pairs, lr 3e-4-vs-3e-3, embedding-only-vs-+encoder-LoRA. Full table in `reports/phase5-run-2026-09-04-transcript.md`. **Recommendation to user: accept the null result and reframe** (tokenizer contribution Phases 1-4 stands alone on the intrinsic metrics; zero-shot NLLB is the honest MT baseline; the downstream section documents what was tried and why lightweight retrofit fails at this scale). Alternatives (full-encoder / decoder-unfreeze / more LoRA / more seeds) all either break the "keep NLLB frozen" framing or are unlikely to cross 33.6. Posed to the user.
- 2026-09-08 - **Local LR-diagnostic result: capacity bottleneck CONFIRMED for the embedding-only Phase 5 recipe.** Ran `local_diagnostic.py` on the RTX 4050 (bf16, warm-start, **lr 3e-3** = 10x the Colab recipe, batch 8). `nllb_zeroshot` reproduced Colab within ~0.5 chrF++ (test_bible 33.58 / test_ood 33.69) -- local pipeline is faithful. `morphbpe/seed0`: dev-loss bottomed at **4.196 at epoch 3** (vs ~4.78 on Colab at lr 3e-4), then floored/oscillated -> early stop ep9. **DEV chrF++ 11.54, test_bible 11.33, test_ood 13.25; 95.5 min.** The 10x LR helped *optimisation* (lower floor, reached faster) but **generation quality did not move** -- same collapse as the two prior runs. THREE embedding-only failures now (random-init @598; warm-start @3,590; warm-start+10xLR @3,590). Init / data-scale / LR are exhausted as cheap levers -> genuine capacity bottleneck: a 6,080x1,024 input embedding with everything else frozen cannot make NLLB-200 translate from a novel Kapampangan tokenisation. Also: bf16 on the 4050 is faster than Colab's fp32 T4 (95.5 min early-stopped vs 122.6 min). Full record in `reports/phase5-run-2026-09-04-transcript.md`. **Decision now due (posed to user): LoRA-on-encoder (the notebook's documented escalation; feasible locally, ~2h/seed) vs. accept the honest low-resource null result and reframe the thesis around the tokenizer contribution + a zero-shot MT baseline.**
- 2026-09-08 - **Built a standalone presentation demo at `D:\Coding\thesis\kapampangan-morphbpe-demo\`** (sibling to the repo, detached), per user request to "isolate that best version for a presentation". Contents: `morphbpe-penalty8/` (the Phase-3-selected `penalty-8` @ vocab-6080 artifact, byte-copied from `experiments/expanded_morphology_v4/artifacts/penalty-8/candidates/vocab-6080/`, fingerprint `f2ea195a...`), `plain-bpe/` (matched Plain-BPE baseline, `005f6da9...`, for the side-by-side), `kapampangan_morphbpe_runtime/` (the repo's `runtime/kapampangan_morphbpe_runtime/` -- pure stdlib, 2 files), `demo.py` (word + sentence comparison, takes a CLI sentence arg), `README.md`, `PROVENANCE.md` (all SHA-256s, verified byte-identical to source manifests). Runs on a bare Python 3.11+ (no venv / pip / internet -- confirmed). Nothing in the repo was modified. The repo itself was deliberately NOT restructured (CLI/scripts/tests/manifests hardcode `experiments/**` paths; ~30 files already uncommitted; a diagnostic job running).
- 2026-09-08 - **Tidied the parent dir `D:\Coding\thesis\` at user request** ("clean this... full tidy into subfolders"). MOVES ONLY, zero deletes; 66 loose files -> 4 new folders. Checked first that no repo code references the moved files (only `../curated_research_dataset/` is a code dependency, left in place). New layout (also written to `D:\Coding\thesis\README.md`): `_archive-bilstm-era/` (35 -- the abandoned Apr-May 2026 BiLSTM "discmorph" + Tagalog-curation era, incl. a 512 MB embeddings CSV), `thesis-manuscripts/` (18 -- every `G4-THESIS-*`, **including `G4-THESIS-PROPOSAL-REVISED (1).pdf`** which `README.md` / `docs/PAPER_TRACEABILITY.md` cite as the design authority -- it now lives one folder deeper), `presentation/` (11 -- defense materials + `bpe_model_diagram.*` + drawio), `reference-material/` (2). LEFT UNTOUCHED: the repo, `curated_research_dataset/`, `datasets/`, `scripts/`, `results/`, `colab/`, `pdf-dls/`, the sibling projects `kapampangan-tokenizer/` + `filipino-tokenizer/` + their `.venv/`, the 49 GB `1773845964108-up-dsp-pld.tar.gz`, and `.tmp/` / `__pycache__/`. The repo itself was not restructured (deliberately -- CLI/scripts/tests/manifests hardcode `experiments/**` paths).
- 2026-09-04 - **New tooling: an isolated local venv for GPU-backed Phase 5 experiments**, per user request ("what should I run locally instead"). User has an NVIDIA RTX 4050 Laptop GPU (6GB GDDR6, Ada Lovelace, bf16-capable Tensor Cores; confirmed via `nvidia-smi` + web search of ASUS TUF A15 specs). Created `runs/nllb-local/.venv` (gitignored, `runs/` is already ignored) via `uv venv`, deliberately **separate from this project's own `.venv`** (kept light per `pyproject.toml`'s `nllb-baseline` extra, no torch) **and from the machine's global Python's existing `torch==2.13.0+cpu`** (installed 2026-08-31 for the LaBSE alignment sweep -- a CUDA build would have overwritten/broken that). Installed via `uv pip install --python runs/nllb-local/.venv/Scripts/python.exe`:
  - **`torch==2.6.0+cu124`** (from `https://download.pytorch.org/whl/cu124`) -- confirmed working: `torch.cuda.is_available()` True, device `NVIDIA GeForce RTX 4050 Laptop GPU`, `torch.cuda.is_bf16_supported()` True.
  - **`transformers==4.57.6`**, **`sentencepiece==0.2.2`**, **`sacremoses==0.2.0`**, **`sacrebleu==2.6.0`**, **`tokenizers==0.22.2`**, **`huggingface-hub==0.36.2`**, **`numpy==2.5.2`** + transitive deps -- matches the Colab notebook's stack.
  - New script `experiments/nllb_finetune_v1/local_diagnostic.py` (tracked, `ruff` clean): mirrors the notebook's warm-start recipe exactly (never `tie_weights()` after the encoder-embedding swap) but reads the bundle files directly off disk (no upload step) and uses **bf16 autocast** instead of the notebook's fp32 -- the 4050's Tensor Cores support bf16 natively, should be markedly faster than Colab's observed 122.6 min/run. CLI-configurable `--lr`/`--epochs`/`--patience`/`--batch`/`--condition`/`--seed`; results append to `reports/phase5-results-local.json`, same key schema as the Colab file, for direct comparison. Default first use: the LR-diagnostic (lr 3e-3, 10x the Colab recipe, epochs<=30, patience 6) to test whether the embedding-only collapse (see the entry below) is a capacity bottleneck or just an undertrained/too-conservative-LR recipe.
- 2026-09-04 - **Phase 5 Colab run (Bible-primary bundle): SECOND embedding-only collapse, plus a free-tier quota wall and a major runtime miscalibration.** User ran the notebook; hit "Cannot connect to GPU backend (usage limits)" partway through `morphbpe/seed1`. Recovered evidence: the downloaded `phase5-results.json` (saved -> `experiments/nllb_finetune_v1/reports/phase5-results-2026-09-04.json`) only has `nllb_zeroshot` (saved before `morphbpe/seed0` finished); `morphbpe/seed0`'s numbers survive only in the pasted console transcript (-> `reports/phase5-run-2026-09-04-transcript.md`); `morphbpe/seed1` trained all 10 epochs but its eval crashed before the summary line printed, so **nothing from seed1 is recoverable**.
  - **`nllb_zeroshot`** (reference, no training): test_bible chrF++ 33.78 / BLEU 11.69, test_ood chrF++ 33.49 / BLEU 9.06.
  - **`morphbpe/seed0`** (10 epochs, warm-started `nn.Embedding(6080,1024)`, batch 8, lr 3e-4): dev-loss 5.034 -> 4.781, still trending down linearly (~0.03/epoch, unplateaued, patience never tripped) -> **DEV chrF++ 12.47, test_bible chrF++ 13.01 / BLEU 0.24, test_ood chrF++ 10.10 / BLEU 0.12. Far below zero-shot on every metric** -- training made it worse than not training. Took 122.6 min.
  - **Reading:** this is the SECOND embedding-only collapse -- random-init at 598 pairs (2026-09-02) and now **warm-started at ~3,590 pairs**. The warm-start hypothesis (starting inside NLLB's embedding space lets the frozen encoder cope) does not hold at either data scale. Extrapolating the dev-loss trend, reaching a "coherent generation" loss range would need ~80+ more epochs (~16h/seed at this pace) -- reads as a **capacity bottleneck** (only the 6,080x1,024 embedding is trainable; every attention/FFN/decoder weight stays frozen), not a data-quantity problem. This is exactly the escalation trigger the notebook itself documented: LoRA-on-encoder, or accept the honest null result.
  - **Runtime miscalibration, separate from the quality finding:** 122.6 min/run is ~4-6x the ~20-35 min estimated when the bundle was built. The notebook runs everything in **fp32** (`fresh_model(..., dtype=torch.float32)`); a T4's fp16 tensor-core throughput is far higher than its fp32 throughput, so **fp16 autocast is the likely fix** and should land before any further Colab spend regardless of which recipe is chosen next -- 3 seeds x 3 conditions was never affordable on free-tier Colab at the observed pace (~18h of GPU time for the trained conditions alone).
  - Free-tier GPU quota is now exhausted for the user's account; resets on Google's own schedule (hours, not immediate). No further Colab runs possible until it resets (or a different account / paid compute is used).
  - **Not yet decided:** LoRA-on-encoder vs. accept the null result vs. one more diagnostic, and the fp16 speed fix. Posed to the user; awaiting a decision.
- 2026-09-03 - **Bible-primary data refresh: the Phase 5 dataset went from 716 to 4,230 pairs; the split, bundle and notebook were rebuilt around it.** User chose (via the "read the handoff" session) to (1) fold in new translation data on disk, (2) regenerate the review sheet, (3) fold in the Gemini batch, (4) pull in GATITOS.
  - **New data = a Kapampangan<->Tagalog Bible parallel corpus** (`D:\Downloads\kapampangan_tagalog_parallel.csv`, from the user's groupmate). 3,085 verse pairs, verse-aligned, columns `id/section/book_kap/book_en/chapter/verse/ref/kapampangan/tagalog`. Books: Genesis 1527, Deuteronomy 956, Judges 602. Clean on inspection (0 empty / 0 identical / 0 dup id / 0 ratio outliers; mean ~29 words/side). **Both thesis proposal PDFs name "the PLOC Kapampangan religious corpus" as the PRIMARY downstream dataset (~13,000 pairs target)** and call the conversational/story material explicitly *supplementary "for register diversity"* -- so this is the thesis's intended core, not an add-on. Copied to `experiments/parallel_extraction_v2/resources/kapampangan-tagalog-bible-parallel.csv` (SHA-256 `9a939bccee28fff...`) + manifest. **Rights UNRESOLVED**: user "thinks it's PLOC/DLSU LTL (LGPL)" but it came from a groupmate and is unconfirmed -- manifest + `meta.json` `rights_note` + notebook data-note all say so; same "flag, user decides" posture as the PLD pairs already in the bundle. **Groupmate to confirm the exact Kapampangan + Tagalog editions and license.** Also flagged: source row Deut 28:30 has text identical to 28:29 (mis-extracted; the real verses differ) -- 1 row, deduped away, non-blocking.
  - `adjudicate.py` extended: new tier **`bible`** (unit = `bible <book> <chapter>` so the split can hold out whole chapters; 3,085 -> 3,084 after the Deut dup) + new tier **`silver_gemini`** (the 500-sentence Gemini batch, kept only if >= 77% content-token attestation in `gemini-batch-word-attestation.csv` AND no `bagaman`/`sasakyan` among the unattested tokens -> **430 kept / 70 dropped ~14%**; AI-generated, word-attested only). `data/verified-pairs.csv` **716 -> 4,230**: bible 3084 / gold_v1 220 / gold_stories 174 / silver_gemini 430 / silver_a 230 / silver_b 92 (the pre-existing 4 tiers byte-unchanged). `ruff`/`mypy` clean.
  - **GATITOS** (`smol_en_pam.jsonl`, 3,993 EN->PAM, CC-BY-4.0) copied to `resources/smol-gatitos-en_pam.jsonl` + manifest, `DATASET_INVENTORY.csv` row flipped to "in repo". **NOT folded into `verified-pairs.csv` or the training bundle** -- it is EN->PAM, the wrong direction for the PAM->FIL task; registered as an auxiliary / lexicon cross-check only. Cite arXiv 2502.12301 / 2303.15265.
  - **`build_split.py` rewritten** (seed 20260903, 4 outputs): **`test_bible` (329)** = whole held-out Bible **chapters**, per-book proportional, chapter-disjoint from train (verse-level random splits leak -- the corpus is formulaic); **`test_ood` (70)** = the same 5 whole native-authored stories + 29 clean gold_v1 sentences as before (register-transfer eval); **`dev` (238)** = held-out Bible chapters + 15 each gold_stories/gold_v1/silver_a; **`train` (3,590)** = the rest (~2,562 Bible + silver_gemini 430 + silver_a/b + stories + vocab + gold_v1 + 24 partial rows). Hard leakage asserts pass. Old combined `test.csv` / `bundle/test.jsonl` removed (superseded).
  - **`build_colab_bundle.py`**: 4 splits, `meta.seeds=[0,1,2]` (past the single-seed regime at ~3.6k pairs), hyperparams batch 16 / epochs 10 / patience 3 / lr 3e-4 / max_new_tokens 160 (Bible verses are long), `test_sets` block, `rights_note` rewritten. Bundle = **6 files** now (train/dev/test_bible/test_ood/meta/vocab). Warm-start kept.
  - **`build_review_artifacts.py`**: `DATASET_INVENTORY.csv` 22 rows (bible added, GATITOS flipped, Gemini status updated); `native-speaker-review-sheet.csv` **545 -> 1,346 rows / 7 batches** (added batch 6 = a seeded 200-verse Bible sample with the verse ref as the id, for catching systematic misalignment; batch 7 = all 430 silver_gemini rows).
  - **Notebook** (`phase5-nllb-morphbpe-finetune.ipynb`) updated: loads the 6-file bundle, evals `test_bible` + `test_ood` separately, 3 seeds, aggregate over both test sets, ~3-4.5 h on a T4 (results incremental, re-run resumes; `"seeds":[0,1]` in meta for a faster pass). `nllb_native` references dropped from the README (was dropped 2026-09-02).
  - Verification: must-not-perturb aggregate hash (v4 artifacts, tokenizer_selection data, v1 report CSVs, story-pairs, user-evaluated, claude-review) **byte-unchanged** (`23c79b6e2454...` before == after). All 4 scripts deterministic on double-run. 135 tests pass; `ruff`/`mypy --strict` clean on all 4.
  - Pre-existing issue noted, not fixed (out of scope -- artifact-immutability): a `gold_v1` story pair carries a lone-surrogate mojibake (`\udc9d` from a broken smart-quote) in `parallel_extraction_v1/matched-pairs.csv`; it round-trips through JSON fine but is ugly. Worth a separate cleanup.
- 2026-09-03 - **Phase 5 first Colab run: the thesis's stated recipe (random-init `nn.Embedding(6080,1024)`, everything else frozen) FAILS at 598 pairs.** `nllb_zeroshot` TEST chrF++ 33.59 / BLEU 10.67; every trained `morphbpe` seed converged to chrF++ ~10-11 / BLEU ~0.3 (loss dropped 8.9->5.2 but translation quality never recovered). Each run took 80-130 min (per-epoch beam-5 dev generation), so 9 runs never fit a Colab session -- the runtime disconnected during `penalty8/seed0`. User chose **warm-start + speed fixes** (over LoRA / null-result / pause). Revision (commit `60da05d`):
  - `build_colab_bundle.py` ships `data/bundle/vocab.json` (`{condition: [id-ordered token strings]}`). Notebook warm-starts each new embedding row from the **mean of NLLB's own sub-token embeddings** for that string; special ids 0-3 mapped onto NLLB's pad/unk/bos/eos rows; pad row zeroed.
  - Checkpoint selection on **dev loss** (one forward pass), generation eval (chrF++/BLEU, beam 4) only once at the end. batch 16, 15 epochs, patience 4, LR 3e-4 -> ~20 min/run.
  - **1 seed** for this pass (`meta.seeds=[0]`); add [1,2] only if a condition beats zero-shot and the gap is worth error bars. Trained `nllb_native` stays dropped.
  - Escalation path if warm-start still can't beat zero-shot: a LoRA-on-encoder condition, or accept the low-resource null result (-> prioritise the native-speaker review + more data).
  - `ruff`/`mypy` clean; 135 tests pass. README + HANDOFF_PHASE5.md updated.
- 2026-09-02 - **Phase 5 first Colab run: `nllb_zeroshot` succeeded (chrF++ 33.59 / BLEU 10.67 on the 70-pair test set, NLLB out-of-the-box Kapampangan->Filipino), then trained `nllb_native` OOM'd a T4 and its dev score collapsed to 5.57 after 1 epoch.** Cause: an untied 256,206 x 1,024 trainable embedding + AdamW moments (~3 GB) on top of the frozen 2.4 GB model + beam-5 generation over the 256K decoder vocab. Fix: **dropped `nllb_native` as a *trained* condition for v1** -- it was the wrong condition anyway (the proposal's baseline is the pretrained off-the-shelf tokenizer = `nllb_zeroshot`, which ran fine). Notebook is now `morphbpe` / `penalty8` / `unigram6080` x 3 seeds + `nllb_zeroshot` = 10 runs, ~2-2.5 h, no OOM (all trained conditions have 6,080-row embeddings). The fair headline comparison is unchanged. 'NLLB tokenizer + Kapampangan adaptation' -> Phase 6 follow-up with a sparse optimizer if the zero-shot gap looks interesting. Also fixed the `torch_dtype` deprecation and a `float(loss)` grad warning. Commit `4e64042`.
- 2026-09-02 - **Phase 5 fairness fix: added `unigram6080` as a 4th
  condition, after a user methodology question ("morphbpe vs native nllb
  *trained on kapampangan* for a fair comparison").** The project already
  designed this control on 2026-08-22 (`train_unigram_ablation.py`): a
  Unigram-LM tokenizer (NLLB's own subword algorithm) trained from scratch
  on this project's Kapampangan corpus at the matched 6,080 vocab, matched
  character inventory + special tokens. The Phase 5 notebook omitted it.
  Now:
  - **Fair headline comparison: `morphbpe` / `penalty8` vs `unigram6080`**
    -- same vocab, same corpus, same fresh-`nn.Embedding(6080,1024)` recipe;
    only the subword algorithm differs. **Reference: `nllb_native`
    (embedding-adapted) + `nllb_zeroshot`** -- the pretrained off-the-shelf
    NLLB-200 tokenizer the thesis proposal names (Scope & Limitation p.15),
    which is confounded by vocab size / corpus / multilingual exposure and
    is not a like-for-like tokenizer test.
  - `build_colab_bundle.py` now also ships `unigram_ids` per row
    (pretokenise the project's way via `pretokenize_normalized` +
    `normalize_text`, Unigram-encode each segment, wrap `<s>`/`</s>` = ids
    2/3; needs `tokenizers` from the `.venv` `nllb-baseline` extra).
    `meta.json` gains the `unigram6080` fingerprint + a `comparison` block.
    Notebook: 12 training runs (4 conditions x 3 seeds) + 1 zero-shot,
    ~3 h on a T4. Disclosed: the `tokenizers` Unigram trainer is not
    byte-reproducible (one frozen instance). `ruff`/`mypy` clean; 135
    tests pass. README + `HANDOFF_PHASE5.md` updated.
- 2026-09-02 - **Checkpoint commit + Phase 5 handoff, per user request**
  ("create a phase 4 checkpoint since I can gather/modify more data and
  restart phase 5"). Committed everything uncommitted (Phases 2 v1/v2,
  Phase 3, Phase 4, Phase 5 scaffold, OCR scripts) as
  **`086603b`** "Checkpoint: Phases 3-4 complete + Phase 5 scaffold
  (pre-data-iteration)" -- 143 files. `AGENT_CONTEXT.md` deliberately left
  untracked (2026-08-22 user decision stands). Added `.gitignore` rule for
  the 22 MB bulk `pld_prompt_entries_pam_fil.csv` (rights unresolved) --
  only its provenance manifest is tracked, matching the NLLB-tokenizer
  policy; the small curated derivatives stay. Wrote **`HANDOFF_PHASE5.md`**
  (committed `907db79`) for a fresh session: the data-change re-run recipe
  is `adjudicate.py` -> `build_split.py` -> `build_colab_bundle.py` -> the
  (data-agnostic) notebook. Confirmed to the user: **yes, Claude reviewed
  the full 719-row `native-speaker-review-sheet.csv`** last turn
  (`resources/claude-review-2026-09-02.csv`, 3 drop / 27 partial, applied)
  -- but that pass is NON-native; a native-speaker pass is still the gate.
  `git reset --hard 086603b` is the restore point for restarting Phase 5.
- 2026-09-02 - **Phase 5 built (split + Colab bundle + notebook), pending
  user run.** User chose: story-level test holdout; skip GATITOS for v1;
  embedding-only, 3 seeds. New experiment `experiments/nllb_finetune_v1/`:
  - `build_split.py` -> `data/{train,dev,test}.csv` (seed 20260902).
    **TRAIN 598 / DEV 45 / TEST 70.** TEST = 5 whole native-authored
    stories held out (`Ing Panabilin kang Roy`, `Ing kekaming
    Komunidad...`, `Kebaytan nang Imang Lily`, `Transportasyun king
    Pilipinas`, `Kaluguran da ka Ima`) = 48 pairs + 22 clean gold_v1
    sentence pairs; `claude_review=='ok'` only. DEV = 15 each
    gold_stories/gold_v1/silver_a. TRAIN keeps silver_b + the 24 `partial`
    rows. Story-leakage asserted (test-story `unit`s never in train/dev).
    Hashes in `reports/split-manifest.json`.
  - `build_colab_bundle.py` -> `data/bundle/{train,dev,test}.jsonl` +
    `meta.json`. Each row pre-tokenises the Kapampangan side with BOTH
    MorphBPE vocab-6080 artifacts (`morphbpe_ids` / `penalty8_ids`, ids in
    [0,6080), `<s>`/`</s>` included) so the notebook runs with **no project
    code**. Bundle ~300 KB.
  - `notebooks/phase5-nllb-morphbpe-finetune.ipynb` (9 cells). Conditions:
    `nllb_native` (encoder embedding untied from `shared` and trained,
    Kapampangan read as `tgl_Latn`), `morphbpe`, `penalty8` (fresh
    `nn.Embedding(6080,1024)` trained) -- each x seeds {0,1,2} -- plus
    `nllb_zeroshot` once. Encoder-embedding-only training (Phase 4 recipe:
    swap after load, never `tie_weights()`), everything else frozen.
    BATCH 8, 30 epochs, patience 6, LR 1e-3, beam-5 gen, sacrebleu
    BLEU + chrF++. Results appended to `phase5-results.json` per run
    (disconnect-recoverable). T4, ~2-2.5 h. `build_*` scripts `ruff`/`mypy`
    clean; 135 tests pass. `.gitattributes` protects
    `experiments/nllb_finetune_v1/data/**`.
  - **Rights**: the split CSVs / bundle contain PLD-derived pairs
    (redistribution rights unresolved) + native-authored stories (author =
    the user) + gold_v1. Flagged in `meta.json` `rights_note`. Colab
    protocol summary + rights review posted in chat before the run.
  - **Expectation set honestly**: 598 silver training pairs adapting a 600M
    model is deep low-resource; a MorphBPE-vs-native gap smaller than the
    across-seed std is not a real effect (a legitimate low-resource-study
    finding either way).
- 2026-09-02 - **Full Claude read-through of the 719-row review sheet,
  applied; the whole 716-pair set is now explicitly labelled SILVER for
  Phase 5.** Per user request ("review it yourself then treat it as
  silver"). Read every row: P1 silver_a (232) ~all correct; P2 silver_b
  (93) mostly correct with a weaker tail; P3 vocab (182) all correct bar 2;
  P4 v1 PLD (38) mostly correct, several folktale rows where the FIL renders
  only part of a longer PAM sentence; P5 stories (174) ~all correct
  (confirms native-authored), ~8 minor slips. Verdicts recorded in
  `resources/claude-review-2026-09-02.csv` (id, pam_text, fil_text,
  verdict, note): **3 `n` (dropped as not-a-pair -- `Caibat ning cuentu...`
  vs "taught Jose to read Spanish"; "why does my child have phlegm?" vs
  "medicine for mouth sores"; `Mayap pu` "fine" vs `Ingat kayo` "take
  care") + 27 `p` (kept, flagged in a new `claude_review` column as
  "partial: <reason>" -- mostly FIL rendering only part of a longer PAM
  sentence, or a minor adverb/number slip)**.
  - `adjudicate.py` extended to apply the review (post-process: drop `n`,
    tag `p`, mark the rest `ok`). **`data/verified-pairs.csv` is now 716
    pairs**: 220 `gold_v1` + 174 `gold_stories` + 230 `silver_a` + 92
    `silver_b`; `claude_review` = 689 ok / 27 partial. Manifest label
    rewritten: "THE ENTIRE SET IS SILVER for Phase 5; a native-speaker pass
    on the review sheet is still the gate for any thesis-gold claim."
  - Review sheet + inventory regenerated (716 rows). `ruff`/`mypy` clean,
    135 tests pass. Next: discuss Phase 5.
- 2026-09-01 - **Native-authored Kapampangan story corpus added -> the
  Phase 5 dataset is now 719 pairs.** User supplied
  `Kapampangan_Stories_Sentence_by_Sentence.md.pdf`: 15 short stories, KP:/
  FIL: sentence-aligned, **174 pairs**. Per the user, written/translated by
  a native Kapampangan speaker -> `gold_stories` tier, use as-is for Phase
  5. This is the **only source of modern / everyday / cultural connected-
  narrative register** in the whole project (PLD is folklore-only or short
  elicitation prompts; the 2026-08-26 gap analysis flagged exactly this
  absence). Topics: school life, environment/recycling, community history,
  Kuraldal, Arti Sta. Rita, transportation, family, an Aeta classmate.
  Translation quality high on inspection; long sentences with subordinate/
  relative clauses (good MT-training diversity).
  - PDF copied into `resources/kapampangan-stories-sentence-by-sentence.pdf`
    (SHA-256 `6175009f4969...`) + manifest.
    `extract_stories.py` (pymupdf, global Python) parses it ->
    `data/story-pairs.csv` (174 rows: pair_id, story_num, story_title,
    pam_text, fil_text; SHA-256 `1ada0005c09d...`).
  - `adjudicate.py` extended: folds `story-pairs.csv` in as tier
    `gold_stories`. **`data/verified-pairs.csv` is now 719 pairs**:
    174 `gold_stories` + 220 `gold_v1` + 232 `silver_a` + 93 `silver_b`
    (i.e. **394 gold / near-gold + 325 silver**). `ruff`/`mypy` clean, 135
    tests pass.
  - Inventory + review sheet regenerated: **21 datasets**;
    review sheet now **719 rows** with a new **batch 5** (the 174 story
    pairs -- "already native-authored; light spot-check only").
- 2026-09-01 - **Built two review artifacts, per user request**
  (`experiments/parallel_extraction_v2/build_review_artifacts.py`, ruff +
  mypy clean, re-runnable):
  - **`DATASET_INVENTORY.csv`** (repo root, 20 datasets) -- every
    thesis-relevant dataset separated + labelled: category (translation 8 /
    lexicon 4 / morphology 3 / monolingual 2 / other / source-text),
    type/direction, live row count + SHA-256 prefix, quality tier,
    **`native_speaker_reviewed`** (14 "no", 2 "no - three non-native
    passes", 1 "partial user spot-check", 1 "partial 97 rows", 1 Gemini
    "pending", 1 external professional), rights/license, provenance, and
    what each feeds.
  - **`experiments/parallel_extraction_v2/reports/native-speaker-review-sheet.csv`**
    (545 rows) -- every PAM<->FIL pair not yet native-verified. **Simplified
    at user request to 6 columns**: `id, batch, kapampangan, filipino,
    correct, comment`. Reviewer fills `correct` (y/n/p/?) and, only if n/p,
    `comment` (free text: what's wrong + the fix). Batches in importance
    order: **1-main** = v2 silver_a (232, Phase 5 primary training),
    **2-extra** = v2 silver_b (93), **3-vocabulary** = v1 external vocab
    (182), **4-double-check** = v1 PLD pairs (38). Companion
    `native-speaker-review-INSTRUCTIONS.txt`. Merge-back joins on the
    normalized pair text; the `id` is just a stable handle. Reviewer can
    stop after batch 1 (or 1+2 = the full 325 silver training set).
- 2026-09-01 - **`google/smol` (GATITOS) checked, per user request.**
  Kapampangan appears only in the GATITOS subset -> `gatitos/en_pam.jsonl`,
  **3,993 English->Kapampangan entries**, CC-BY-4.0, professional human
  translation. It is a **lexicon**, not sentences: 93% single English words
  (3,699), 181 two-word, 113 with >=3 words (short conversational phrases
  like `how are you` -> `Komusta naka`). English-only pivot; SmolSent /
  SmolDoc have **0** rows for `pam`. Some entries lean Tagalog/borrowed
  (`why` -> `bakit`, `good morning` -> `mayap a umaga`). Downloaded to the
  scratchpad for inspection (SHA-256
  `256228b4b86418d5525184eff3fb019f0461100a8c94039fd09f1a0d5bc37e81`), NOT
  yet copied into the repo. Assessment: does not close the FIL<->PAM
  sentence-pair gap, but it is the best-licensed / best-provenance
  Kapampangan lexical resource available -- worth pulling in as an EN->PAM
  **auxiliary / silver lexical resource** for Phase 5 (GATITOS was
  purpose-built to seed low-resource MT) and as a lexicon cross-check.
  Cite SMOL (arXiv 2502.12301) + GATITOS (arXiv 2303.15265). Held pending a
  user decision on whether to bring it into the repo now or after the v2
  review.
- 2026-09-01 - **v2 candidate review returned + adjudicated -> a 545-pair
  tiered dataset for Phase 5.** User ran an automated dictionary-alignment
  pass over the 849 candidates (NOT a native-speaker review -- explicitly
  "grain of salt, not a native speaker"): 95 `accept`, 754 `review`. Claude
  then read through all 314 mutual-best + 43 non-MNN accepts: the
  mutual-best set is **~90% genuine translation pairs** (the user's
  dictionary pass was over-conservative -- obviously-real pairs like
  `Filipinu ya I James, o Americanu?` / `Pilipino si James, o Amerikano?`
  landed in `review` only for lack of dict coverage). `experiments/parallel_extraction_v2/adjudicate.py`
  combines the three non-native signals (LaBSE sweep + MNN, user dict
  verdict, Claude read-through) with a tight explicit EXCLUDE list (the
  `Iso_MinPairs`/`Iso_Kinship`/`Iso_Time` units = structurally not
  translation pairs; ~14 named rows that are clear topic mismatches, e.g.
  `Isulat ing lagiu` "write the name" vs `Isulat sa pisara` "write on the
  board") and merges with the v1 gold:
  - `data/verified-pairs.csv`, SHA-256
    `22388b435122f7b9de6a98203a9b76d285045cd77cc9e8ceb252ed6ba9ead1f3`:
    **545 pairs = 220 `gold_v1` (unchanged) + 232 `silver_a` + 93
    `silver_b`.** Silver by unit: Utt_News 112a/27b, Utt_Educ 26a/10b,
    Utt_Medical 20a/5b, Utt_Interrogatives 20a/2b, STORY 17a/7b,
    Utt_Greetings 12a/4b, Utt_CommonExpressions 6a/26b, Utt_Salawikain
    8a/5b, Utt_Essay 6a/6b, Iso_Ordinal 3a/1b, Utt_Letter 2a.
  - **Honest label (in the manifest, summary, and here): `silver_a`/`b` are
    adjudicated by THREE non-native passes; NOT native-speaker gold.**
    Usable for Phase 5 low-resource fine-tuning as silver; a native-speaker
    validation pass is still required before any thesis-gold claim. The
    user's evaluated CSV is copied into `resources/` with a provenance
    manifest.
  - This turns the data picture from "220 pairs, ~40-row test set,
    uninterpretable" into a real train/dev/test split (e.g. keep the 220
    `gold_v1` as the held-out test set, train on ~325 silver). Confirms the
    2026-08-31 second-pass finding: PLD's shared-name `Utt_*` files DO carry
    a large matched subset that v1's sample-reading missed, `Utt_News` most
    of all.
  - `ruff`/`mypy --strict` clean on `adjudicate.py`; 135 tests still pass.
- 2026-08-31 - **Tooling installed for the PLD full-pool alignment pass**
  (`experiments/parallel_extraction_v2/`), per the standing policy. All into
  the machine's **global/system Python** (`D:\Coding\Python\python.exe`,
  Python 3.13.3, first on `PATH`) via its own `pip` (pip 26.1) --
  **not** this project's `.venv`, **not** `pyproject.toml`. Consistent with
  the 2026-08-26 OCR-tooling precedent: investigative tooling for one
  specific pass, not a project dependency; a fresh environment or a
  different machine would need to reinstall. `.venv` stays clean and
  matching `pyproject.toml` (still just the `dev` + `nllb-baseline` extras).
  User explicitly approved the install (chose "proceed with a" over a Colab
  round-trip).
  - **`sentence-transformers` 6.0.1** -- multilingual sentence embeddings
    for bitext mining. Default model `sentence-transformers/LaBSE`
    (~1.8GB, downloaded to the HF cache on first use) -- a model built for
    translation-pair retrieval. Kapampangan is not among LaBSE's languages,
    but its heavy surface-vocab overlap with Tagalog makes cross-lingual
    retrieval good enough to surface candidates for human review.
  - **`torch` 2.13.0+cpu** -- pulled in by `sentence-transformers`; CPU
    build (no CUDA). This is the `torch` install the project had
    deliberately kept off this machine until now; it lives in global
    Python, not `.venv`.
  - **`transformers` 5.16.1**, **`scikit-learn` 1.9.0**, **`numpy` 2.5.2**,
    **`scipy` 1.18.1** -- transitive dependencies of the above.
  - Only used by `experiments/parallel_extraction_v2/align_candidates.py`.
    `build_pools.py` in the same folder is pure stdlib and needs none of it.
- 2026-08-31 - **Second pass over the parsed PLD `.log` data, per user
  request -- found parallel_extraction_v1 aligned from the collapsed
  slice.** v1 worked from the 1,924-row *canonical inventory*
  (`pld_prompt_inventory_pam_fil.csv`), which keeps one representative per
  `(file, ordinal)` slot. But `prompt_ordinal` was randomised per speaker
  (e.g. `Iso_Kinship` ordinal 1 is `ama`/`amang`/`ampon`/`apo sa tuhod`
  depending on the speaker), so that collapse discarded most of the
  content: the raw parse in `pld_prompt_entries_pam_fil.csv` (114,438 rows,
  already on disk, no re-extraction) holds **~4,682 distinct PAM /
  ~4,157 distinct FIL sentences**, vs the ~591/214 the inventory exposed.
  - Built `experiments/parallel_extraction_v2/build_pools.py`: rebuilds the
    full distinct sentence+phrase pools per shared-name elicitation file
    plus a folktale cross-file unit (5 PAM `Utt_Story*` files vs the single
    FIL `Utt_Story.txt` -- the strongest parallel signal v1 found).
    Result: **15 alignment units, 1,606 distinct PAM / 1,725 distinct FIL,
    ~348k candidate pairs to score.** Biggest units: `Utt_News` (325/360),
    `Utt_Educ` (318/351), `Utt_Salawikain` (141/159), STORY (190/193),
    `Utt_Medical` (136/127), `Utt_Essay` (124/139),
    `Utt_CommonExpressions` (96/95), `Utt_Greetings` (78/77),
    `Utt_Interrogatives` (82/77), `Utt_Letter` (34/54). Source CSV copied
    into `resources/` with a SHA-256 provenance manifest
    (`ccd3b48023e1...`), `resources/`+`data/` protected `-text` in
    `.gitattributes`.
  - `align_candidates.py`: LaBSE embedding cosine + lexical overlap
    (token Jaccard, char-3gram cosine, length ratio) + mutual-nearest-
    neighbour flag, per unit, emitting a reviewer-ready `candidate-pairs.csv`
    (blank `reviewer_verdict`/`reviewer_notes`). **Candidates only, not
    verified pairs** -- same discipline as v1: nothing enters a dataset
    until the user reviews it. Deterministic (849/314/154 identical on
    re-run), `ruff`/`mypy --strict` clean, 0 U+FFFD in the output.
  - **Result: 849 candidate rows; 314 mutual-best (reciprocal nearest
    neighbour); 154 with emb_cosine >= 0.80.** Spot-inspection of the top
    mutual-best rows shows they are *genuine* PAM-FIL translation pairs --
    e.g. `Mitas na naman ing precio ning LPG` / `Tumaas na naman ang presyo
    ng LPG`; `Seli ne ning Petron ing Caltex LPG` / `Binili ng Petron ang
    Caltex LPG`; `Filipinu ya I James, o Americanu?` / `Pilipino si James,
    o Amerikano?`; proverb `Itang mapag-alinlangan, madalas yang
    malalacuan` / `Yaong mapag-alinlangan, madalas mapagiwanan`.
    **`Utt_News` (135 mutual-best) is the key finding: v1 dismissed it as
    "independently authored" from a SAMPLE -- the full sweep shows it has a
    large genuinely-translated subset.** Other productive units:
    `Utt_Educ` (39 MNN), `Utt_Interrogatives` (28), STORY folktales (26),
    `Utt_Medical` (25), `Utt_Greetings` (13), `Utt_CommonExpressions` (11),
    `Utt_Salawikain` (11), `Utt_Essay` (12). Noise: `Iso_*` units are
    marginal; a few identical named entities (`La Nina`/`El Nino`).
  - **Realistic yield now looks better than the earlier ~100-400 estimate**
    -- if the user's review confirms most of the 314 mutual-best plus a
    fraction of the rest, ~300-600 new verified pairs -> ~500-800 total
    with the existing 220, enough for a genuine train/dev/test split.
  - **NEXT: user reviews `data/candidate-pairs.csv`** (accept/reject/annotate
    the `reviewer_verdict` column), starting with the 314 mutual-best rows.
    Then merge verified pairs with the existing 220 and freeze the Phase 5
    train/dev/test split.
  - The WAV/Whisper idea was assessed and rejected: Whisper has no
    Kapampangan (the side we need); the FIL prompt text is already
    extracted; alignment is a semantic-matching problem, not an ASR one.
  - Known gap, not chased: only 177 PAM / 131 FIL `.log` session files are
    in the parse (~200 speakers/language expected in PLD). A bounded
    `tar --wildcards '*.log' -O` re-stream (text only, no WAVs) would
    confirm coverage, but `tar -tzv` on the 49GB archive is very slow
    through Git Bash (no output in 280s) -- deferred as low-value vs the
    alignment work.
- 2026-08-31 - **Data-strategy conversation (deferred since Phase 2) --
  in progress.** The original mandate's ~13,000-pair training target is not
  reachable from any existing source: 220 verified pairs now; the PLD
  archive's realistic sentence-pair ceiling is low hundreds (most
  shared-name files are independently authored per language); the 90k-row
  corpus is monolingual; no hidden parallel corpus exists (2026-08-25 audit
  stands). Options put to the user: (A) reframe Phase 5 as low-resource
  adaptation [recommended], (B) time-boxed PLD alignment pass, (C) scale up
  silver generation, (D) back-translation via Tagalog. User asked to also
  weigh (1) recombination augmentation and (2) Whisper on the PLD WAVs.
  Assessment given: augmentation is worth a *labeled-silver ablation* built
  from verified frames + fillers and validated through v4's morphology
  analyzer, but never counted as reviewed pairs and won't fix the diversity
  gap; Whisper is not worth it (no Kapampangan model). User then asked for
  the `.log` second pass (above), which is the concrete first action --
  "do all" the layered approaches, starting with the v2 alignment pass.
  Thesis-target wording decision deferred until the v2 review shows the
  real pair count. **A's low-resource reframing holds regardless of how
  much the layers add** -- they make the low-resource story stronger, not
  high-resource.
- 2026-08-31 - **Phase 4 complete: the NLLB-200 embedding-swap assumption
  is verified on real weights, with one operational caveat.** User ran the
  handoff notebook on Colab (Tesla T4, `torch` 2.11.0+cu128, `transformers`
  4.57.6, `facebook/nllb-200-distilled-600M` =
  `M2M100ForConditionalGeneration`, 615M params). 7 of 8 mechanical checks
  pass:
  - `shared` (256,206 x 1,024) starts tied across encoder-input,
    decoder-input, and `lm_head` -- confirmed.
  - The encoder's `embed_tokens` can be replaced (direct attribute
    assignment, NOT `set_input_embeddings`, which also repoints the
    decoder) with an independent `nn.Embedding(6080, 1024)`; after freezing
    everything else, the ONLY trainable tensor is that new embedding
    (exactly 6,225,920 params).
  - Forward+backward with random source ids + real `tgl_Latn` labels:
    gradient reaches only the new embedding (`grad_sum` 108.85);
    `shared`/decoder/`lm_head` grads are `None`. Loss 11.32 (~`ln(256206)`,
    expected for a random encoder embedding). Logits stay `[2, 6, 256206]`.
  - `model.generate()` runs encoder(6,080 vocab) -> decoder(NLLB vocab) end
    to end; all output ids in target range (decoded text meaningless, as
    expected).
  - **The 1 "fail" is expected HF behaviour, not a blocker:**
    `model.tie_weights()` re-points the encoder `embed_tokens` back to
    `shared` (reverts it to 256,206 x 1,024). `from_pretrained` calls
    `tie_weights()` at load; `resize_token_embeddings` and
    `save_pretrained`/`from_pretrained` round-trips can too. `lm_head` <->
    `shared` tying survived the re-tie. **Phase 5 requirement:** apply the
    encoder-only swap AFTER model load, do not call `tie_weights()` again,
    and re-apply the swap after any checkpoint reload (save the custom
    encoder embedding as a separate `state_dict`).
  - Also confirmed for Phase 5 wiring: `decoder_start_token_id` 2,
    model `pad_token_id` 1 (source tokenizer `<pad>` stays 0, independent),
    target lang code `tgl_Latn` (no `fil_Latn` in NLLB-200),
    `scale_embedding=True` (encoder multiplies by ~sqrt(1024)=32, so init
    the new embedding at std `1024**-0.5`).
  - Files: `nllb/phase4-architecture-verification.json` (raw, SHA-256
    `35e04b62c93135b533d28824a3a2ee821886e2fa9fa014f2102e82fdf1b572af`),
    `nllb/phase4-architecture-verification.md` (verdict + Phase-5 to-dos),
    `nllb/phase4-provenance-manifest.json`. `nllb_contract.py`'s
    `unverified_integration_property` string is now `integration_property`
    plus an `integration_property_verification` object recording the
    verdict + caveat; regenerated the contract
    (`contract_fingerprint` `786def27...` -> `87640c4e...`), full gate green.
    The contract still points `artifact_fingerprint` at the old canonical
    6,080 tokenizer -- Phase 5 repoints it to the chosen v4 artifact(s).
- 2026-08-28 (Phase 3 session) - **Phase 4 notebook written**
  (`notebooks/phase4-nllb-architecture-verification.ipynb`, 11 cells),
  handed to the user to run per the Colab protocol (Claude Code cannot
  execute Colab). It verifies the one unverified assumption in
  `nllb_contract.py` -- "expose a genuinely independent source embedding
  without changing tied target embeddings or output projection" -- on the
  real `facebook/nllb-200-distilled-600M` weights: confirms `shared`
  (256,206 x 1,024) starts tied across encoder-input / decoder-input /
  `lm_head`; swaps the encoder's `embed_tokens` for a fresh
  `nn.Embedding(6080, 1024)` via direct attribute assignment (NOT
  `set_input_embeddings`, which M2M100 also repoints the decoder); freezes
  everything else; runs forward+backward with random source ids + real
  Tagalog (`tgl_Latn`) labels; asserts only the new embedding has a
  gradient, `shared`/decoder/`lm_head` grads are None, logits stay
  256,206-wide, an explicit `tie_weights()` leaves the encoder independent,
  and `generate()` still runs. Emits a verdict JSON the user sends back
  (-> `nllb/`, and updates the `nllb_contract.py` note). Two Phase-5
  conditions both use vocab 6,080, so `SRC_VOCAB=6080` in the notebook.
  GPU: T4/free is enough (single forward/backward, not training); CPU also
  works. ~8-10 min, download-dominated. Not run yet.
- 2026-08-28 (Phase 3 session) - **Phase 3 Part 1 COMPLETE: the
  long-standing "vocab size and penalty/dropout are unselected" blocker is
  resolved.** User signed off on all three methodology choices (50/50
  split; fold in all 97 user-adjudicated Tier F rows using the user's
  corrected analysis; report best-vocab-per-family + a global winner). New
  isolated experiment `experiments/tokenizer_selection_v1/`:
  - `build_reference.py` -> `data/reference-morphology.csv`, **534 rows /
    656 gold boundaries**, SHA-256
    `e7e77fbad536ab45dd158d5f94aea518170c90aafcb712acbcb244dae5895238`:
    452 Tier A/B silver (non-function, `tokenizer_target` reconstructs) +
    50 Tier F user-auto-parsed + 20 Tier F user-monomorphemic
    (zero-boundary "do not over-split" rows) + 12 Tier F hand
    surface-mapped (nasal assimilation / medial d->r / vowel hiatus / `-ng`
    ligature dropped / reduplication fused -- every row justified in
    `reports/tierF-mapping-decisions.csv`, shown to the user before
    freezing) + 15 Tier F excluded as genuinely ambiguous. The 74
    function-word/clitic rows are held out of boundary F1 and tracked as a
    "kept-whole rate" instead. **Label: silver + partial user adjudication,
    NOT independent native-speaker gold.**
  - `freeze_split.py` -> `data/dev.csv` (272 rows / 335 boundaries / 230
    root families) and `data/test.csv` (262 / 321 / 231), 50/50 stratified
    by (process family x has-boundary), **root-family disjoint (0 lexical
    leakage, asserted)**, seed 20260828. dev SHA-256
    `c36f662b31d882503d7bde33a245cba6626e8b34c780a082628e1cd992b34275`,
    test `1eff199e25c8969aa9f2defebff2032702465019f927829f888217b40144ed8c`.
  - `run_selection.py` -> `reports/selection-report.{json,md}`: all 27
    candidates (9 conditions x {6080,8192,16384}) scored on DEV and TEST
    with type-weighted (each word once) boundary P/R/F1, exact-segmentation
    match, pairwise MCF1, fertility, and zero-boundary kept-whole rate.
    Selection on DEV: max boundary F1, tie-break exact-match then lower
    fertility. Deterministic: identical SHA-256 + identical numbers on
    every re-run. `ruff format`/`ruff check`/`mypy --strict` clean on all
    three scripts; full suite 135 passed (no `src/`/`tests/` change).
  - **DEV winner: `penalty-8` @ vocab 6,080** -- DEV boundary F1 0.4639
    (P 0.4884 / R 0.4418), exact 0.2610, MCF1 0.2481, fertility 2.114.
    **TEST confirmation: boundary F1 0.4093** (P 0.4393 / R 0.3832), exact
    0.2405, MCF1 0.2006. TEST is a one-shot confirm on the root-disjoint
    half; the ~0.05 F1 drop is within the expected optimism gap and it
    still beats every non-penalty/non-stochastic condition comfortably.
  - **Robust findings (portable; absolute F1 is repo-specific silver):**
    (1) boundary F1 is **monotone in the crossing penalty** at every vocab
    size and every split -- exactly the pattern every prior silver metric
    in this repo showed, now confirmed on genuinely held-out data;
    (2) **smaller vocab is better for boundary retention** -- 6,080 >
    8,192 > 16,384 at every condition (bigger vocab merges more
    aggressively: precision climbs, recall collapses, e.g. plain BPE F1
    falls 0.20 -> 0.16 -> 0.07 across sizes);
    (3) best-vocab-per-family all land on 6,080 except `morphbpe` (8,192,
    but essentially flat 0.2682 vs 0.2651);
    (4) `plain` (0.198 DEV) << `morphbpe` hard-constrained (0.268) <<
    weighted grid (`penalty-1..8` 0.359 -> 0.464) ~ `stochastic` (0.41-0.42)
    > `unigram-ablation` (0.293).
  - **Phase 5 tension, flagged for the user:** the committed
    hard-constrained `morphbpe` family (Part 2) is the **weakest MorphBPE
    variant** on held-out morphology quality -- 0.268 DEV / 0.15-0.17 TEST,
    barely above plain BPE. Direct encodings confirm it (not a bug):
    `sinulat` -> `sin|ulat` (misses the `-in-` infix; `penalty-8` gets
    `s|in|ulat`), `sumulat` -> `sum|ulat`. The purely-local hard constraint
    rarely changes the greedy merge outcome at inference because a
    boundary-crossing merge learned from unprotected occurrences elsewhere
    is still reapplied -- exactly what v4's `run_experiment.py` code comment
    predicted, now measured. Phase 5 must decide: keep hard-constrained
    `morphbpe` as the paper-faithful headline condition (its whole point is
    being the literal algorithm), or switch the NLLB integration to
    `penalty-8` (the actual best), or run both. No code change made pending
    that decision.
  - Marks the blocker that has been open since v1: `weighted_morphbpe_v3`,
    `expanded_morphology_v4`, `vocab_ablation_v1`, `boundary_safe_v1`, and
    the stochastic grid all explicitly deferred vocab/penalty/dropout
    selection "until independent development and test morphology are
    available." They now are (silver, but genuinely held-out and
    dev/test-disciplined).
- 2026-08-28 (Phase 3 session) - **Phase 3 Part 2 complete: added the
  paper-aligned hard-constrained MorphBPE family to v4.** New isolated,
  additive script `experiments/expanded_morphology_v4/train_constrained_morphbpe.py`
  (mirrors `train_stochastic_morphbpe.py`/`train_unigram_ablation.py`
  exactly): trains `ConstrainedBPETrainer` -- the literal Asgari et al.
  (2025) constraint as this repo operationalizes it everywhere else
  (`source_adjudicated_v2`'s `morphbpe`, `source_adjudicated_v1`,
  `vocab_ablation_v1`): ordinary greedy BPE, one rule, never merge across a
  protected boundary; **no penalty, no dropout** (that is the `penalty-*`
  weighted *extension*, deliberately not this) -- on v4's own expanded-
  morphology resegmented stream `runs/prepared/training-stream.jsonl` at
  6,080/8,192/16,384. Output: new `artifacts/morphbpe/` family
  (`candidates/` + `determinism-rebuild/`) plus
  `reports/constrained-morphbpe-{training-report,runtime-evaluation}.json`.
  - Verified: two independent in-memory builds + a separate on-disk
    determinism-rebuild all byte-identical; `protected_boundary_merge_violations`
    = 0; every pre-existing v4 artifact family (`plain`, `penalty-1/2/4/8`,
    `stochastic-p4-d0.1/0.2`, `unigram-ablation`) and every repo-wide
    preserved artifact byte-unchanged by before/after directory hashing.
    Full test suite (135 passed), `ruff format --check`, `ruff check`,
    `mypy --strict` all green. No `src/` change -- experiment-local script
    only.
  - Artifact fingerprints: 6,080 (4,488 merges)
    `5c34233ebd33939aad1c6af9ccfb041855ccfa84a98b9894a24a4ed54c24803d`;
    8,192 (6,600 merges)
    `68a68b26f2d16f2cf83a868e40ade5e312a6eaf03e05fa978cdd776f969c7d4a`;
    16,384 (14,792 merges)
    `16e8be7baf3fff145c7a225abbbfe336bedd35a2e44a5f7645e738c04ff35fc5`.
    Training report fingerprint
    `36377f6f8cc747be0ebe8843f52041724c1d99bcbaa90113cd492840aea405f2`.
  - Silver boundary F1 against v4's *own* resegmentation audit (same
    diagnostic the other families report; NOT the held-out selection):
    6,080 = 0.3699, 8,192 = 0.3749, 16,384 = 0.3702 (MCF1 0.156/0.163/0.176,
    fertility 2.30/2.21/2.03). Sits between `plain` (~0.17-0.25) and
    `penalty-1` (~0.44) on this metric, as expected -- the weighted grid
    actively demotes boundary-crossing merges corpus-wide, the hard
    constraint is purely local. This is the paper-faithful condition Phase 5
    integrates with NLLB regardless of where it ranks on this silver metric.
- 2026-08-28 (Phase 3 session) - **Phase 3 Part 1: reviewed the existing
  morphology-evaluation infrastructure and proposed a held-out dev/test
  methodology; posted to the user with a small-sample POC, awaiting
  sign-off before the full grid pass** (per the handoff's explicit
  "report back ... before running a full selection pass" gate).
  - Infra found: v4's `run_experiment.py validate()` already computes
    **boundary F1** (`_runtime_metrics`) and **MCF1**
    (`_morphological_consistency_f1`), and `evaluate_unigram_ablation.py`
    mirrors them for the Unigram tokenizer -- but all against v4's *own*
    rule-derived `runs/segmentations/resegmentation-audit.jsonl` (5,897
    rows where v4 changed a boundary vs v2) + `morphology-index.jsonl`,
    frequency-weighted, explicitly a self-referential training-corpus
    diagnostic, never held-out. Metric code is clean and reusable.
  - Proposed held-out reference source: `experiments/morphology_gold_v1/`
    (650-row triaged set + full 97-row user adjudication). Overlap check:
    638/650 gold surfaces are in v4's training stream (expected -- same
    corpus family), but the gold *segmentations* are an independent
    annotation effort, so evaluating against them is legitimate as long as
    dev/test discipline holds and no config was ever picked on them (none
    was). Only 99/650 gold words appear in v4's own resegmentation audit --
    the gold set is a genuinely broader, more independent evaluation
    surface than what v4 currently self-scores against.
  - Proposed construction: drop Tier D (1 structural defect) and the 74
    function-word/clitic rows (no decomposition -> track separately as a
    "kept-whole rate", not in boundary F1); base pool = Tier A + Tier B
    non-function rows whose `tokenizer_target` reconstructs `normalized`
    after stripping reduplication `~` = **452 rows / 569 gold boundaries**;
    then fold in the 97 user-adjudicated Tier F rows using the *user's*
    corrected analysis, not the contested candidate one (~50 parse cleanly
    to surface boundaries, ~20 are monomorphemic zero-boundary "don't
    over-split" tests, ~27 need light manual surface-mapping for nasal
    assimilation / d->r). Reduplication follows the dataset's own
    convention (reduplicant NOT split from root; only affix boundaries
    count) -- a documented divergence from v4's internal convention.
    Label: **silver + partial user adjudication, NOT independent
    native-speaker gold.**
  - Proposed split: stratified by (tier x process-family), seeded
    (proposed seed 20260828), with **root-family disjointness** enforced
    across dev/test to prevent leakage. Ratio (50/50 vs 60/40), whether to
    include the user-adjudicated Tier F rows, and selection scope (one
    global vocab x condition winner vs. best vocab per condition family,
    since Phase 5 is committed to the hard-constrained family regardless)
    posed to the user as the three open questions.
  - Proposed metrics: primary = type-weighted (each word once) boundary
    P/R/F1 over internal boundary char positions, same formula as
    `_runtime_metrics`; secondary = exact-segmentation match rate, MCF1 on
    the split, fertility, function-word kept-whole rate. Selection: full
    grid on DEV, pick max DEV boundary F1 (tie-break exact-match then lower
    fertility), re-report that config + the whole grid on TEST.
  - POC (scratch, read-only): draft 452-row reference, deterministic
    ~113-row sample, all 15 `plain`/`penalty-*` x 3-size candidates scored.
    Plain BPE F1 0.06-0.19 vs any MorphBPE penalty 0.26-0.43; penalty
    monotone in F1; sample tracked the full pool within ~0.02 F1. Pipeline
    proven; numbers align with the existing
    `unigram-ablation-boundary-metrics.md` trends (different absolute
    values because this is the broader, more independent reference the
    existing metric never used).
  - Planned home for the finished work: new isolated experiment
    `experiments/tokenizer_selection_v1/` (frozen split CSVs + SHA-256
    manifest, eval script reusing the v4 metric functions, selection
    report).
  - **-> Superseded by the "Phase 3 Part 1 COMPLETE" entry above: the user
    signed off on all three choices and the full pass ran.** The only
    deviation from this proposal is the final counts (534 rows / 50 auto +
    20 mono + 12 manual + 15 excluded, vs. the ~estimates here) and that
    the split is stratified by (process family x has-boundary), not by
    (tier x process) -- tier was dropped as a stratum because the
    root-disjointness constraint already scrambles it and process family is
    the dimension the metric actually varies on.
- 2026-08-28 - User asked for a self-audit of gaps/issues missed this
  session, after catching one directly (the Gemini-review-concurrency
  point above wasn't written down anywhere until asked). Found a real,
  concrete class of gap on inspection: **prose pair-counts in
  `experiments/parallel_extraction_v1/README.md`,
  `reports/parallel-extraction-summary.md`, and
  `reports/external-vocab-verification.md` still said "39 pairs"/"181
  pairs" after the same-day dictionary-verification corrections (39 -> 38
  PLD pairs; 181 -> 182 external-vocab pairs) had already changed the
  actual data files** -- the CSVs were rebuilt and correct, the narrative
  text describing them was not. Fixed all three files, plus this file's
  own top-of-file Status line (same stale 39/181 breakdown, coincidentally
  landing on the same 220 total). While fixing, **caught a mistake in the
  fix itself**: initially wrote "13 excluded" for the external-vocab track
  (reasoning that item 87 moved from excluded to accepted), but the actual
  `external-vocab-excluded.csv` still has 14 rows -- item 87's entry was
  kept as an explanatory redirect note, not removed, so 14 was already
  correct; corrected back with an explanation of why 14 rows remain
  correct despite one no longer being a true exclusion. Also updated
  `reports/external-vocab-verification.md`'s "Concrete errors" section,
  which still described item 118 using the now-disproven `pldpair_037`
  claim as if it were solid corroboration. Re-ran both build scripts fresh
  after all edits to confirm the final numbers (38 / 182) match the
  documentation exactly, not just individually plausible. Lesson: a
  same-session correction to a data file needs an explicit check for
  every place its old numbers were quoted in prose, not just the
  file that computes them.
- 2026-08-28 - User asked whether to start Phase 3 now or wait for the
  Gemini batch's external review to come back. Clarified: **they are
  independent and can run concurrently, through Phase 3 and Phase 4**.
  Phase 3 (vocab/penalty/dropout selection) evaluates tokenizer
  segmentation quality against morphology gold data -- no dependency on
  any translation-pair data at all. Phase 4 (NLLB architecture
  verification) is purely about the embedding-swap assumption -- also no
  dependency. **The dependency only becomes real at Phase 5** (fine-tuning
  needs actual trustworthy training data as input) -- that is the point to
  check whether the review has come back, not before Phase 3 or 4. Wrote
  this into `HANDOFF_PHASE3.md`'s Phase 2 summary and its "Immediate next
  step" framing so a fresh session doesn't wait unnecessarily or, in the
  other direction, forget to check before Phase 5.
- 2026-08-28 - User asked whether a reviewer-sendable file exists for the
  Gemini 500-sentence batch and what it looks like. Built
  `experiments/parallel_extraction_v1/build_gemini_review_sheet.py`,
  reusing `verify_gemini_batch.py`'s existing row parser (same 500 rows
  the word-attestation check already read, no separate hand-transcription)
  to produce `reports/gemini-batch-review-sheet.csv`: flat columns
  (`item_num`, `category` derived from the source file's 11 section
  headers, `kapampangan`, `filipino_tagalog`, `english_gloss`,
  `grammatical_feature_as_labeled`, plus blank `reviewer_verdict`/
  `reviewer_notes` columns) -- same PAM/FIL/English column shape as the
  document the user originally sent. Sent to the user via `SendUserFile`.
- 2026-08-28 - **Mined the 40 newly-OCR'd PDFs (Step 3, `runs/source-ocr-v2/`)
  for morphology/lexicon evidence**, per user request. Extracted all 16,783
  unique word types across the batch (118,186 occurrences) and compared
  against the existing lexicon/evidence (`training-lexicon.json` +
  `word-evidence.csv`, 125,496 known keys combined): 3,859 word types not
  already known. The top of that list by frequency turned out to be
  dominated by English linguistics-methodology prose (an academic paper
  discussing Kapampangan grammar in English), not new Kapampangan
  vocabulary -- but two genuine, substantive finds came out of following
  up the more distinctive entries:
  - **A real, citable academic source found and added to the registry**:
    `sl-008-martizano-slang-pampangos-2024.pdf` turned out to be Michael
    R. Martizano's "A Qualitative Study on the Slang Words and
    Socio-Cultural Expressions of the Pampangos" (Ignatian International
    Journal for Multidisciplinary Research, Vol 2 No 6, June 2024, DOI
    `10.5281/zenodo.11516426`) -- a real published study, 15 native-speaker
    informants from Tarlac city, documenting 16 modern Kapampangan slang
    terms each with a definition and an example sentence (Kapampangan +
    English translation, several also with an embedded Tagalog gloss for
    the individual word). This is genuinely new: the only source anywhere
    in this project documenting modern colloquial slang register, as
    opposed to historical/formal dictionaries (Forman, Bergano, Samson) or
    PLD's formulaic elicited phrases. Added as
    `martizano2024_slang_pampangos` (tier C) in
    `experiments/internet_root_reconciliation_v1/source-registry.json`.
    Full term list, for a future session to formally extract into a
    tracked pair/lexicon dataset (not done this pass -- flagging the find
    was in scope, building a new dataset from it was not explicitly
    asked): `opu/pu` (yes, respectful), `meyatu` (harmed by an unseen
    force; FIL gloss "nabati"), `patawas me` (bring to a faith healer),
    `bari-bari apu` (spoken when passing a "haunted" spot at night; FIL
    gloss "tabi-tabi po"), `tawu` (food prepared for a fiesta; FIL gloss
    "handa"), `taksyapo`/`taknaydo` (mild swear, "what the hell"),
    `dyandirit` (won't happen/won't be done), `misdan a yatut` (naive),
    `pasirkulatuk` (to have a sickly child's nickname changed,
    superstition), `borbolen` (crazy), `o-jo` (term of endearment, from
    Tagalog slang "Oh Jowa"), `alang-atdo` (foolish/thoughtless; FIL gloss
    "walang isip"), `arya` (superstition; FIL gloss "pamahiin"), `keni`/
    `mekeni` (come with me/us), `diyablus` (bad person), `salibatbat`
    (Holy Week penitence ritual; FIL gloss "penitensya"), `atin yang
    ditak` (mentally ill; FIL gloss "meron siyang konti"). Each has a
    full example sentence in the paper's Table 1 (e.g. `Meyatu ya.` =
    "Nabati siya / He was harmed by an unseen being"; `A borbolen. E mo
    balu ing gagawan mo.` = "You're crazy. You don't know what you are
    doing").
  - **Confirmed real usage of `mekipag-`**, one of the affixes
    `EVIDENCE.md` explicitly lists as "deferred, genuinely open" pending
    evidence: found as one of two multiple-choice answer options
    (`mekipag-apir`, `mekipagbeso-beso`) in an elementary MTB-MLE reading
    worksheet (`las-mtb2-kapampangan-q1-w1-8-wcc`, page 6) asking how a
    child showed respect to an elder. Real usage evidence, not a formal
    dictionary/grammar citation -- worth a future session weighing whether
    this (plus any further search) is enough to move `mekipag-` off the
    deferred list, not done this pass.
  - The lower-signal remainder of the "new word" list was mostly academic
    prose (from the Martizano paper itself) and author-citation surnames,
    not further pursued. One other source
    (`terms-expressions-and-images-reflecting-different-cultures`) turned
    out to be unattributed student coursework (a GE5 class homework list,
    no methodology or citation) with heavy overlap with vocabulary already
    in this project (`marimla`, `mapali`, `malati`, `nanu`, `pota`,
    `masanting` all already confirmed elsewhere) -- deprioritized, not
    deep-dived further.
- 2026-08-28 - **Direct dictionary verification of open word-level disputes**,
  using the real PDF text-search capability gained in the OCR session
  (`pymupdf`) to full-text-search Forman (1971), Bergano (1732/Samson
  translation), and Samson (2011) directly, rather than leaving items as
  open disputes. Real corrections resulted, not just confirmations:
  - **`palakingkingan`/`palasingsingan` (item 118, the ring-finger/pinky
    conflict)**: full-text search of all three dictionaries found **zero
    hits for either form in any of them**. Both this experiment's own
    "ring finger" claim and the external document's "pinky" claim are
    equally unattested by primary sources -- genuinely unresolved, not
    settled in either direction. Downgraded the kept `palakingkingan`
    pair from `high` to `medium` confidence in
    `experiments/parallel_extraction_v1/build_matched_pairs.py` to reflect
    this; updated the item 118 exclusion note in
    `build_external_vocab_pairs.py` accordingly.
  - **Found and fixed a real error in this session's own earlier work**:
    `pldpair_037` (PAM `Malingmingan` paired with FIL `kalingkingan` as
    "pinky finger", justified only by a shared `-lingking-` surface
    pattern) was wrong. Forman (1971) p.69 confirms `kalingkingan` =
    "little finger" (direct gloss, plus a usage example on p.15), but
    Bergano's 1732 dictionary p.266 glosses `MALINGMINGAN` as **"the
    temples / sides of the head" (Latin *tempora*)** -- not a finger at
    all. The two words are unrelated; this was a false-cognate match from
    surface similarity alone, the exact error class this project's own
    Phase 1 adjudication already flagged once (the `galang-galangan`
    wrist/ankle case). Removed the pair from `build_matched_pairs.py`
    (39 -> 38 pairs); no FIL "temples" word exists in that specific
    `Iso_BodyParts.txt` list to substitute instead.
  - **Re-checked the 4 uncorroborated external-vocab exclusions with
    direct full-text search, not just absence-of-evidence**:
    - `Gipang` (tooth): confirmed unattested (zero hits, all three
      dictionaries). `ipan` confirmed correct instead -- Forman p.62 uses
      it compositionally (`busbus ipan` = "tooth cavity", lit. "hole-tooth").
    - `Binti` (leg): **confirmed wrong**, not just unattested -- Bergano
      p.111 glosses `BINTI` as "Noun, Courage, manliness", confirmed again
      by the Spanish-index cross-references on pp.476/498 (`Brio`/vigor
      and `Esfuerzo`/effort both list `Binti` as the Kapampangan
      equivalent). Completely unrelated to "leg."
    - `Bunso`/`Bunsso` (youngest child): **confirmed correct** --
      Bergano p.124: `"BUNGSO. Strictly speaking, the youngest child, or
      the youngest among siblings..."` This one was wrongly excluded
      before; moved to accepted (`extvoc_087`, using the attested
      `Bunsso` alternate, excluding the still-unattested `Anaktian`).
      181 -> 182 accepted pairs.
    - `Mahina` (weak): the one apparent hit (Samson p.350) is a false
      positive -- `mahina` as a substring inside `imahinacion`
      ("imagination", a Spanish loanword), not a real match. Stays
      excluded; still no genuine attestation found.
  - Net result: `experiments/parallel_extraction_v1` now has **220 total
    pairs** (38 PLD-derived + 182 external-vocab-verified), one correction
    (removed), one confidence downgrade, one reclassification
    (excluded -> accepted). This is exactly the kind of self-correction
    this project's verification discipline is meant to produce -- errors
    found and fixed, not just new claims added.
- 2026-08-28 - **Added the missing `mirikitani1971_speaking_kapampangan`
  entry to `experiments/internet_root_reconciliation_v1/source-registry.json`**,
  closing the documentation gap flagged in Open risks. Confirmed via web
  search: original publication 1971 (University of Hawaii Press, PALI
  Language Texts: Philippines series, ISBN 9780870225321), with a 2021
  ebook reprint (ISBN 9780824885922, DOI via De Gruyter Brill) -- corrects
  this session's earlier assumption that 2021 was the original publication
  year; it was the reprint. Registry entry documents both ISBNs, the
  authoritative DOI URL, and is explicit that the specific PDF copy this
  project actually used traces to a shadow-library filename (unlike the
  other sources here, which came from a library catalog, an open-access
  edition, or a CC-licensed dataset) -- the redistribution-rights
  implication is noted, not newly resolved, matching this project's
  existing local-only-extracted-text posture.
- 2026-08-26 - **Step 3 of the OCR work complete**: first-pass extraction
  (`scripts/extract_new_pdfs.py`) run across all 40 previously-untouched
  PDFs in `pdf-dls` (1,054 pages total, 3.6 min -- most had usable
  embedded text, only ~10% of pages needed OCR fallback). A real bug was
  caught and fixed mid-run: two distinct files (different `wikang-kapampangan`
  PDFs, different page counts/content) initially collapsed onto the same
  `source_id` slug and the second silently overwrote the first's output on
  disk; fixed by keeping a short hash fragment from each file's own
  `-pr_<hash>` suffix as a disambiguator (genuine duplicate downloads, e.g.
  the two identical `pangadi-bayu-ibuklat-ing-pasyon` copies, still
  correctly collapse to one shared output). Re-ran clean; verified both
  `wikang-kapampangan` sources now have their correct, distinct page counts
  (53 and 69) on disk.
  - **Found a genuine, but modest-value, OCR gap**: 32 pages across 3
    sources (`wikang-kapampangan` x2, `word-recognition`) returned
    near-zero text despite having real Kapampangan content -- confirmed by
    direct visual inspection, not assumed. The content is children's
    alphabet/vowel flashcard slides (image-heavy, e.g. "Aa" + ice-cream-cone
    icon + the word "apa"; "Ii" + river icon + "ilug"); the same exact
    slide appears verbatim in both `wikang-kapampangan-5cbbb798` and
    `word-recognition`, confirming the two sources share overlapping
    material. Tested 5 different Tesseract page-segmentation modes
    (PSM 3/4/6/11/12) directly against one such page -- none reliably
    recovered the actual vocabulary words, only fragments of the large
    letter labels, with the textured background read as noise. This
    appears to be a genuine Tesseract weakness for this specific
    layout (bold text over a busy/colorful background, sparse rather than
    paragraph structure), not a fixable configuration issue found so far.
    Content value is modest (single vocabulary words, not connected
    grammar) -- **not pursued further this session**; would need either a
    different OCR engine (e.g. a deep-learning-based one, which needs the
    heavier torch/CUDA install this session deliberately avoided earlier)
    or manual transcription of the ~32 affected pages if this specific
    vocabulary is ever needed. Left as a documented, located gap rather
    than either silently dropped or over-invested in.
  - Manifest: `runs/source-ocr-v2/new-pdfs-manifest.json` (gitignored);
    39 output directories under `runs/source-ocr-v2/text/` (40 files minus
    1 genuine duplicate pair correctly merged).
- 2026-08-26 - **Real mistake, self-inflicted, while fixing a smaller
  bug**: while re-running Step 3's new-PDF extraction after fixing a
  `source_id` slug collision (see the extract_new_pdfs.py entry below),
  ran `rm -rf runs/source-ocr-v2/text/*` intending to clear only the
  affected new-PDF outputs -- but Step 2's comparison-pass raw text
  outputs (`mirikitani-speaking-kapampangan/`, `forman-grammar-scan/`,
  `forman-grammar-notes/`, `dialect-word-list/`, `paggamit-apat-pagsabi/`,
  `bayung-ortograpiyang-kapampangan/`) live under that same parent
  directory and were deleted too, since the glob was too broad.
  - **Actual impact is low, confirmed directly, not assumed**: the
    per-page *comparison results* (`runs/source-ocr-v2/reports/
    mirikitani-speaking-kapampangan-comparison.csv`,
    `forman-grammar-scan-comparison.csv`, `forman-grammar-notes-comparison.csv`)
    -- the actual findings already reported to the user and documented in
    the Decisions entries above (0 flagged Mirikitani pages, 4 flagged
    Forman pages with exact page numbers/char counts) -- were **not**
    touched, since they live in `reports/`, a sibling directory, not
    `text/`. Only the raw fresh-OCR *text* output was lost, which is a
    regenerable intermediate artifact (re-running
    `scripts/rerun_ocr.py` reproduces it), not unique evidence. The
    source PDFs themselves (`pdf-dls/`, `Downloads/`) were never touched
    by any command this session and are unaffected.
  - Not regenerated as part of this fix, since nothing downstream depends
    on the raw text (only the comparison CSVs, which survived) -- can be
    re-run later if the raw per-page OCR text is specifically wanted.
  - **Lesson for future sessions**: `runs/source-ocr-v2/text/` is a
    shared parent directory across both the Step 2 (comparison-pass) and
    Step 3 (new-PDF first-pass) work in this same folder tree; a targeted
    `rm` should name the specific subdirectories being cleared, not
    `text/*`, even when a fix feels urgent and time-pressured.
- 2026-08-26 - **Traced prior tool/package installations outside this
  session**, per user request, across every Python environment findable on
  this machine (not just this repo's own `.venv`):
  - **This repo's own `.venv`** (`D:\Coding\thesis\kapampangan-morphbpe-paper-v1\.venv`)
    -- clean, matches `pyproject.toml` exactly (`dev` extras: hypothesis,
    mypy, pytest, ruff; `nllb-baseline` extras: huggingface_hub,
    tokenizers; plus their transitive dependencies). No undeclared drift
    found. (Its own `python.exe` has no `pip` module -- this project
    manages it via `uv`, per the README's documented `uv pip install`
    usage; package listing was done by reading `site-packages/` directly.)
  - **The machine's global Python** (`D:\Coding\Python`, resolved first on
    `PATH`) -- was **empty** before this session (confirmed via `pip list`
    immediately after this session's installs: only `pypdf`, `pymupdf`,
    `pytesseract`, and their transitive deps `packaging`/`pillow`/
    `typing_extensions` are present). No prior undocumented installs found
    here.
  - **`D:\Coding\thesis\.venv`** (a *separate* top-level venv, sibling to
    this repo, not part of it) -- **found genuinely undocumented prior
    installs**: `sentencepiece==0.2.1`, `tokenizers==0.23.1`,
    `huggingface_hub==1.14.0`, `typer==0.25.1`, `rich==15.0.0`, plus an
    editable install of `kapampangan-tokenizer==0.1.0` (the separate Rust
    tokenizer project, see below). Created 2026-04-13 (predates this
    project's `AGENT_CONTEXT.md` history); no `requirements.txt` or
    similar manifest exists explaining what installed these or why --
    almost certainly early NLLB/tokenizer-exploration work from a prior
    session, given the SentencePiece/HF-tokenizers combination matches
    NLLB-200's own tokenizer stack. Left untouched; noted here as the
    clearest example of exactly the undocumented-installation gap the new
    Scope/constraints policy above is meant to close going forward.
  - **`D:\DevTools\KapampanganTokenizer\python-env\dev-py313`** and
    `\wheel-smoke` -- environments for a **separate, adjacent Rust/PyO3
    project** (`kapampangan-tokenizer`, its own `Cargo.toml`/`maturin`
    build, external to this repo). `dev-py313` has `build`, `maturin`,
    `mypy`, `pytest`, `ruff`, `pyarrow`, `librt`, `truststore` plus its own
    editable `kapampangan-tokenizer` install; `wheel-smoke` is a minimal
    install-smoke-test venv. Not this repo's concern to maintain, but
    recorded here since it's part of the same broader "tokenizer and
    thesis development" effort the user asked about.
  - Two other `python` entries on `PATH`
    (`AppData\...\WindowsApps\python`, `msys64\ucrt64\bin\python`) are not
    real installations worth tracking -- the former is an inert Microsoft
    Store app-execution-alias stub, the latter has no `pip` and shows no
    sign of use.
- 2026-08-26 - **Second-pass OCR verification results, Mirikitani
  "Speaking Kapampangan"** (the source with the most morphology-rule
  citations in `EVIDENCE.md`, and the one the evidence report itself
  flagged as noisy/"must be checked visually before acceptance"): all
  1,012 pages re-rendered and re-OCR'd via `scripts/rerun_ocr.py` in 18.8
  minutes. **Result: 0 flagged pages of 1,012** -- fresh Tesseract output
  matched the existing extracted text closely enough on every single page
  that none crossed the comparison thresholds (neither "found content the
  original missed" nor "did substantially worse than the original") in
  either direction. This is a strong, independently-verified result: an
  entirely different rendering+OCR pipeline (`pymupdf` render + Tesseract
  5.4.0, vs. the original pass's own renderer + `Windows.Media.Ocr`
  `en-US`) found nothing to recover across the whole book. Whatever
  noisiness the evidence report observed in this source appears to be
  inherent to the underlying scan quality (consistent across both
  independent extraction methods), not an artifact of either specific
  pipeline -- so a further OCR pass on this source is not expected to
  help; any remaining quality concerns on specific cited pages still need
  the visual-check-before-acceptance discipline `EVIDENCE.md` already
  calls for, not a different OCR engine. Full per-page comparison in
  `runs/source-ocr-v2/reports/mirikitani-speaking-kapampangan-comparison.csv`
  (gitignored).
  - **Combined with the Forman/paggamit-apat-pagsabi/bayung-ortograpiyang-kapampangan
    results above, Step 2 of the user's "all of the above" second-pass
    request is now complete**: one genuine recovery (the mirrored-scan
    Foreword page), zero others across 1,381 total pages checked
    (1,012 Mirikitani + 154 + 100 Forman + the 5 individually-verified
    zero-text pages from the other three sources). Step 3 (the ~35+
    completely untouched PDFs already sitting in `pdf-dls`) remains open.
- 2026-08-26 - **Second-pass OCR verification results, Forman (both
  works)**: `scripts/rerun_ocr.py` re-rendered and re-OCR'd
  every page of `forman-grammar-scan` (154 pages, 4.5 min) and
  `forman-grammar-notes` (100 pages, 2.5 min) using the newly-available
  `pymupdf`+Tesseract pipeline, comparing fresh output against the
  existing extracted text page-by-page. **Result: clean** -- zero pages
  where fresh OCR found content the original pass missed; only 4 pages
  total (grammar-scan p.153; grammar-notes pp.9-11) where fresh OCR did
  *worse* than the existing text (flagged `fresh_much_shorter`), which is
  the expected direction and directly consistent with
  `reports/SOURCE_OCR_EVIDENCE_REPORT.md`'s own finding that "the existing
  Forman... text layers were generally better than a new OCR pass." No
  action needed on Forman; confirms the original extraction was already
  solid for this source. Full per-page comparison in
  `runs/source-ocr-v2/reports/forman-grammar-scan-comparison.csv` and
  `forman-grammar-notes-comparison.csv` (both gitignored, matching
  `runs/source-ocr/`'s existing redistribution-rights posture).
- 2026-08-26 - **Tooling installed this session for OCR/PDF verification
  work** (traceability record, per user request). All installed into the
  machine's **global/system Python** (`D:\Coding\Python\python.exe`,
  Python 3.13.3, resolved via `which python` -> `/d/Coding/Python/python`
  first on `PATH`) -- **not** this project's own `.venv`, and **not**
  added to `pyproject.toml`. These are investigative tools for
  `runs/source-ocr-v2/`, not a project dependency; a future session on a
  different machine (or after this global environment changes) would need
  to reinstall them. Nothing here touched the project's own editable
  install or its tracked dependencies.
  - **`pypdf` 6.16.2** (`pip install pypdf`) -- direct PDF page/object
    inspection (raw stream bytes, XObject/Form/Image structure,
    per-page embedded-text extraction) without needing a system PDF
    rasterizer. Used to compare raw JBIG2-compressed image bytes across
    pages byte-for-byte (see the page-42 investigation below) and to
    inspect page resource dictionaries. Cannot decode JBIG2 itself (no
    `jbig2dec` binary available; attempting `.get_data()` on a
    JBIG2-filtered stream raises `DependencyError`), so raw/undecoded
    byte comparison was used instead of pixel comparison where needed.
  - **`pymupdf` 1.28.2** (`pip install pymupdf`, imports as `fitz` --
    deprecated alias, `import pymupdf` is the current recommended import)
    -- **the key capability gained this session**: a real, working PDF
    rasterizer with native/bundled JBIG2 decoding, filling the exact gap
    `EVIDENCE.md` documented as blocking visual verification during the
    original OCR pass ("this environment has no PDF rasterizer
    (`pdftoppm`/`poppler` and Python `fitz`/`pypdf` are both
    unavailable)"). Used for `page.get_pixmap(dpi=...)` page rendering
    and `page.get_text()` embedded-text extraction throughout this
    session's verification work and the `scripts/rerun_ocr.py`
    second-pass script.
  - **`pytesseract` 0.3.13** (`pip install pytesseract`) -- thin Python
    wrapper calling the `tesseract` binary via subprocess; only the
    Python package was installed by this session.
  - **Tesseract OCR 5.4.0.20240606** -- **already installed by the user**
    (`C:\Program Files\Tesseract-OCR\tesseract.exe`), not installed this
    session; located via filesystem search since it wasn't on `PATH`.
    Only `eng` + `osd` language data present (`tesseract --list-langs`) --
    no dedicated Kapampangan/Tagalog/Filipino model, so OCR runs against
    the English model, matching how the original pass used
    `Windows.Media.Ocr`'s `en-US` model for the same reason.
  - **`winsdk`, attempted, FAILED to install** -- tried as a route to call
    `Windows.Media.Ocr` directly from Python (reusing the *exact* engine
    the original pass already validated), but `pip install winsdk` fails
    building its wheel on this machine (requires Visual Studio C++ build
    tools, not present). Abandoned in favor of Tesseract once the user
    confirmed it was already installed.
- 2026-08-26 - User asked whether the prior OCR/text-extraction pass over
  the source PDFs (`runs/source-ocr/`, used throughout `expanded_morphology_v4`'s
  `EVIDENCE.md` and this project's other source-grounded work) could have
  missed pages, and whether a second pass was warranted. Investigated
  `runs/source-ocr/source-manifest.json` directly rather than assuming:
  - **No pages were skipped during extraction, for any of the 14 processed
    sources**: `pdf_pages` (total PDF page count) exactly equals the
    number of per-page records in every source's `pages` list, including
    Forman's two works (`forman-grammar-scan`, 154 pages; `forman-grammar-notes`,
    100 pages) and Mirikitani's `Speaking Kapampangan` (1,012 pages).
  - **A small number of "zero-text" pages exist** (both `embedded_chars`
    and `ocr_chars` are 0): 4 in `forman-grammar-scan`, 1 in
    `forman-grammar-notes`, 5 in `mirikitani-speaking-kapampangan` (plus a
    few more scattered across other sources, not individually checked this
    pass). **All 10 of the Forman/Mirikitani ones were directly visually
    inspected** (the pipeline saves a rendered PNG for every OCR-triggered
    page) and confirmed genuinely blank pages in the physical books, not
    extraction failures -- the 5 Mirikitani ones are even byte-identical
    (same SHA-256), consistent with a shared blank-page template. `OCR was
    attempted on every one of them (with no error thrown) and correctly
    found nothing, exactly as expected for a blank page.
  - **Also checked the softer "low but nonzero character count" signal**
    (pages far below their source's per-page median), since a genuine
    extraction failure could in principle still register a few stray
    characters rather than a clean zero. Spot-checked the most extreme
    cases in `mirikitani-speaking-kapampangan` (page 572: 13 characters;
    page 600: 38 characters; page 148: 101 characters) by reading their
    actual extracted text directly -- all three turned out to be
    legitimate, correctly-captured glossary/vocabulary-list pages with
    only one or two short entries (e.g. page 572's entire content is `532
    uran rain`), not garbled or partial extractions. Most of the other
    low-count pages sampled by page number are early-numbered (front
    matter: title page, copyright page), consistent with genuinely sparse
    content rather than a defect.
  - **Conclusion: no evidence of missed pages or systematically degraded
    extraction; a second OCR pass is not warranted for coverage.** Not
    exhaustively checked: the remaining ~14 low-nonzero-count pages across
    Mirikitani/Forman not individually sampled, and the zero-text pages in
    the other 11 processed sources (`dialect-word-list`: 1,
    `paggamit-apat-pagsabi`: 1, `bayung-ortograpiyang-kapampangan`: 3) --
    the strong, consistent pattern found here makes a similar explanation
    likely for those too, but they were not individually confirmed this
    pass.
- 2026-08-26 - User supplied a third material, a 500-sentence
  Filipino-Kapampangan batch pasted directly in chat (no file, no
  citation), confirmed AI-generated (Google/Gemini). This directly
  addresses the category gap identified in this same session's earlier
  answer (naturalistic, structurally varied full sentences: negation,
  tense/aspect, subordination, comparatives, everyday/workplace/travel/
  health registers -- none of PLD's folklore-only prose covered any of
  this). Per explicit user decision, verification was deliberately scoped
  to a **mechanical word-level attestation check only** -- given 500
  sentences at this grammatical complexity, dictionary lookups can confirm
  a word exists but cannot certify a whole sentence's grammar or meaning,
  which needs native-speaker/linguist review this project has consistently
  deferred on elsewhere. Saved verbatim to
  `resources/gemini_kapampangan_sentence_batch.md` (provenance noted: no
  external file existed, content only existed in the chat message).
  - **Result**: 86.8% of 5,207 PAM content tokens are attested in this
    project's existing evidence (`word-evidence.csv`/`training-lexicon.json`);
    only 18% of sentences (90/500) have every content word attested --
    expected given how attestation rates compound across ~10-word
    sentences, not itself evidence of poor quality.
  - **A concrete, checkable pattern surfaced beyond the bare percentage**:
    two of the most frequent unattested tokens are objectively
    untranslated Tagalog, verifiable within the batch itself rather than
    against any external source -- `Bagaman` ("although") appears
    untranslated in 8 sentences while 14 other sentences in the same batch
    correctly use genuine Kapampangan `Maski`/`Agyang` for the identical
    meaning; the full Tagalog spelling `sasakyan` ("vehicle") appears in 8
    sentences, more often than the Kapampangan-contracted `saskyan` (4
    sentences) used elsewhere in the same batch. This suggests a
    meaningful fraction of the batch mixes in un-adapted Tagalog rather
    than consistently applying Kapampangan vocabulary, which the headline
    86.8% attestation rate alone would not surface.
  - **No sentences from this batch were added to the pair dataset.** This
    is a coverage signal only, explicitly not a verification pass -- see
    `reports/gemini-batch-word-attestation.md` for the full token
    frequency breakdown.
- 2026-08-26 - User supplied a second reference file,
  `D:\Downloads\filipino_kapampangan_parallel_corpus.md` (214 numbered
  PAM-FIL items across 13 thematic categories plus 3 narrative excerpts),
  asking to keep working PLD and which category needs more data.
  **Found extensive, precise verbatim overlap with this experiment's own
  PLD-derived pairs before doing anything else with it**: 20 of the 214
  items reproduce `experiments/parallel_extraction_v1`'s own
  `pldpair_001`-`039` exactly, including a cross-domain pairing that took
  manual PLD analysis to discover and exact accented-character
  transcriptions -- too precise to be coincidental. User confirmed the
  file is AI-generated, which explains the overlap (very likely reflects
  this session's own prior output back). Per user decision, treated only
  the non-overlapping items as candidates and individually verified each
  one against this project's own existing evidence
  (`word-evidence.csv`/`training-lexicon.json` attestation, this session's
  own direct PLD reading, and prior adjudicated findings elsewhere in this
  repo) before accepting any -- built as a new, clearly separate track
  (`build_external_vocab_pairs.py`, `reports/external-vocab-pairs.csv`),
  never merged into the PLD-derived pair set since the provenance and
  verification method differ. Copied the source file into `resources/`
  with a provenance manifest entry documenting its AI-generated,
  non-authoritative status, matching this project's established discipline
  of copying-with-provenance even for informal sources.
  - **Result: 181 pairs accepted** (84 high-confidence, 97 medium) out of
    214 items; **14 excluded** with a stated reason each; 20 identified as
    duplicates. A `missing` completeness assertion in the build script
    guarantees every one of the 214 items is classified as accepted,
    excluded, or duplicate -- nothing could silently fall through.
  - **Verification caught real errors in the AI-generated source**, not
    just formality: item 118 claims PAM `Palakingkingan` = "pinky finger,"
    directly inverting this experiment's own careful PLD-derived analysis
    (`palakingkingan` = ring finger, `malingmingan`/`kalingkingan` =
    pinky) -- flagged as an **unresolved conflict**, not silently accepted
    or dropped. Item 109 claims PAM `Lupa` = "face," contradicted by the
    same document's own item 145 using `Lupa` for "earth/ground" (a far
    more plausible cognate meaning) -- an internal self-contradiction.
    Item 167 offers `Magsali` for "to sell," contradicting the same
    document's own item 166 using `Sali`/`Sumali` for "to buy" (a likely
    buy/sell mix-up). Item 66 offers `Labing-addua` ("twelve," per the
    document's own item 65) as an alternate for "twenty" -- a clear
    copy-paste error; the correct alternate `Adduang pulu` was kept. All
    four excluded/corrected, not silently accepted.
  - **Two items filled genuine gaps** this session's own earlier PLD
    close-reading had explicitly left unmatched: item 207 supplies a FIL
    translation for a PAM sentence
    (`Nucarin ya ing seli cung lapis nandin?`) seen in raw
    `Utt_Interrogatives.txt` data during the first PLD pass but never
    matched at the time; its verb root (`seli`/`sali`, bought/buy) is
    independently confirmed by this project's own 2026-08-25 Phase 1
    adjudication finding.
  - **Answered the user's "what category needs more" question**: with
    vocabulary now well covered (220 pairs total across both tracks --
    pronouns, numbers, family, body parts, food, nature, common verbs,
    adjectives all represented), the thinnest remaining category is
    **naturalistic, structurally varied full sentences**. Every piece of
    connected narrative prose found anywhere so far (PLD's Story/Essay
    domains, this document's 3 narrative excerpts) is drawn from the same
    single folklore register (the Bernardo Carpio legend, the
    Turtle-and-Monkey fable, the Iput-Ipot/Amomongo fable) -- there is
    still no example anywhere in this project's holdings of negation,
    varied tense/aspect, subordinate clauses, comparatives, or any modern/
    everyday register sentence beyond short formulaic greetings and
    interrogatives.
- 2026-08-26 - User spot-checked all 28 sentence-level pairs from
  `experiments/parallel_extraction_v1` (same session as the pass that
  built them) and returned a linguist-quality review, not just a pass/fail:
  **one pair rejected outright, not merely downgraded** -- a proposed
  `Utt_Salawikain.txt` proverb pair (PAM's walking-pace proverb vs. FIL's
  river proverb, both loosely about "quiet/slow = deep") had been recorded
  as a `medium`-confidence conceptual paraphrase on the theory that they
  express the same lesson through a different vehicle. The user identified
  this as wrong: the two proverbs teach **genuinely different morals**
  (PAM: deliberation/caution yields a deep, lasting result; FIL: a quiet
  demeanor can mask hidden depth or danger) that merely share a
  deep/shallow surface vehicle -- not the same wisdom at all. Removed from
  the pair set entirely, with the rejection reasoning left as a comment in
  `build_matched_pairs.py` in place of the entry (methodology takeaway:
  shared imagery/vehicle across two proverbs is not itself evidence of a
  shared lesson -- the moral must be checked independently). Three further
  pairs were confirmed as valid translations but annotated with real
  grammatical caveats the user caught that this session's close reading
  had missed: a politeness-register mismatch in a `Utt_Greetings.txt`
  condolence pair (PAM formal/plural `ye pu` vs. FIL informal/singular
  `mo`), a declarative-vs-interrogative mood shift in a `Utt_StoryMatsing.txt`
  partial pair, and a verb-aspect shift (contemplative/future vs.
  imperfective/present) in an `Utt_Interrogatives.txt` pair -- all three
  kept at their original confidence tier with the caveat recorded in the
  pair's `note` field, since they remain genuine translations. The
  remaining 24 of 28 pairs, including all 3 `exact_translation_partial`
  Story/Essay pairs, were confirmed accurate as originally recorded. Final
  set after this round: **39 pairs** (27 sentence-level + 12 word-level Iso,
  the latter not yet reviewed by the user). User said they will
  independently try to find more sentence pairs; next-step decision
  (continue PLD extraction, discuss training-scale strategy, or move to
  Phase 3) is open, see Plan checklist above.
- 2026-08-26 - Phase 2 (real extraction/alignment pipeline) executed as an
  initial pass, per the phased handoff mandate's explicit instruction to
  scope an initial pass and validate methodology on a sample before
  scaling. Built `experiments/parallel_extraction_v1/`, copying two already-
  derived CSVs byte-for-byte into `resources/` with a SHA-256 provenance
  manifest, and protected `resources/` in `.gitattributes` matching
  `translation_gold_v1`/`morphology_gold_v1`'s existing pattern.
  - **Corrected a structural assumption in the original mandate**: the 48GB
    PLD archive is not parsed text -- a full `tar -tzv` listing (run to
    completion, 336,263 entries) confirmed it is raw per-speaker WAV audio
    plus one `.log` session file per speaker, across 10 languages (`BIK CEB
    ENG FIL HIL ILO PAG PAM TSG WAR`), no other file types. **No extraction
    of the archive was necessary or performed**: a prior session (per
    `curated_research_dataset/README_pld_kapampangan_datasets.md`) had
    already streamed the whole archive once without extracting it and
    parsed every `.log` file's prompt text into
    `pld_prompt_entries_pam_fil.csv` (114,438 raw rows) and
    `pld_prompt_inventory_pam_fil.csv` (1,924 deduplicated canonical
    prompt-slot rows), both of which existed locally and cover all the
    archive's text content. Disk space is a non-issue for this phase.
  - **Diagnosed precisely why `kapampangan_mt_pld_pam_fil_curated.csv`/
    `_order_guess.csv` fail**, beyond the "shifted/shuffled blocks"
    finding already in `translation_gold_v1`: `prompt_ordinal` identifies
    an elicitation *slot* (a target meaning), not a stable per-item index --
    many speakers each record their own phrasing for one slot (13-64
    `observed_variants` per canonical slot). Critically, the PAM and FIL
    elicitation sessions numbered slots **independently**: e.g. in
    `Utt_Greetings.txt`, PAM slot 5 canonically means "Merry Christmas"
    while FIL slot 5 means "I apologize for my mistake." Slot *counts*
    match exactly within every shared-named domain (e.g. `Utt_Medical.txt`:
    22=22), which is presumably why naive ordinal matching looked
    defensible, but slot *content* order is never shared.
  - **Built a real close-reading alignment**, per explicit user decision
    (direct manual matching, like Phase 1's MT-pair triage, not an
    automated embedding-similarity model) after a broader domain scan (also
    user-requested) to catch domains beyond the first ~17 identified by
    name-matching alone. Every pair is recorded only as a `(pam_domain,
    pam_ordinal, fil_domain, fil_ordinal)` reference into the copied
    canonical inventory -- `build_matched_pairs.py` looks up the actual
    text programmatically and fails loudly on any missing key, so no
    Kapampangan/Filipino text was ever hand-retyped (avoiding a real risk
    surfaced mid-session: this session's own terminal initially rendered
    some accented characters as `�`, which looked like source-data
    corruption but a direct codepoint check of both source CSVs confirmed
    zero genuine U+FFFD characters in either file -- a pure terminal
    rendering limitation, not real damage; the reference-based build
    approach means this scare had no chance of propagating into the
    output regardless).
  - **Result: 40 pairs (35 high-confidence, 5 medium-confidence) from 13
    domains fully read**, after a second pass (same session, user asked to
    finish the remaining candidates before moving on) closed out every
    domain identified in the first pass. First-pass sentence-level result:
    28 pairs from `Utt_Greetings.txt` (formulaic greetings/thanks),
    `Utt_Salawikain.txt` (proverbs), `Utt_Essay.txt` (a comparative
    folktale essay), five PAM story files matched against FIL's single
    interleaved `Utt_Story.txt` (the strongest finding -- FIL's file
    turns out to interleave sentences from five recognizable Kapampangan
    folktales PAM recorded separately, including the Bernardo Carpio
    legend and a firefly/gorilla fable with character names "Iput-Ipot"
    and "Amomongo" appearing verbatim on both sides), `Utt_CommonExpressions.txt`,
    and `Utt_Interrogatives.txt`. Even within these confirmed-parallel
    domains, typically only 15-50% of slots yielded a confident match; the
    rest were duplicates or slots deliberately left unmatched because no
    confident counterpart could be identified (e.g. several
    `Utt_Interrogatives.txt` sentences share a grammatical template with
    a different specific name substituted per language, which is not a
    translation pair and was excluded rather than forced).
  - **Confirmed non-parallel, evidence-based**: `Utt_News.txt` and its
    "second-wave" expansion set (`Utt_News/Literature/Medical/Tourism_Set02/03.txt`
    on the PAM side, `TGLNEW_*` on the FIL side -- 10 files, 400 PAM slots /
    440 FIL slots total, by far the largest shared-name block in the
    archive) turn out to be independently-authored real news/medical/
    literature/tourism content per language despite matching slot counts,
    not translations -- sampled, not exhaustively read, but unambiguous in
    every sample checked (e.g. PAM medical content discusses vaccines and
    cancer cells; FIL medical content discusses a specific stroke patient
    and flu symptoms). `Utt_Medical.txt` and `Utt_Educ.txt` base files
    showed the same pattern in an 8/22 and 5/15 slot sample respectively.
  - **Second pass closed out every remaining candidate, with two
    principled zero-pair results, not gaps**: `Utt_Letter.txt` (5x5 slots,
    both read in full -- unmistakably the same register as Andrés
    Bonifacio's "Ang Dapat Mabatid ng mga Tagalog" on both sides, but the
    five sentences each language's session happened to excerpt do not
    overlap with each other; forcing a match here would pair sentences
    sharing only era/register, exactly the failure mode this phase exists
    to avoid) and `Iso_MinPairs.txt` (9x9 slots -- not merely unmatched but
    structurally inapplicable: every row on both sides is a within-language
    phonetic minimal-pair contrast, e.g. PAM `kabud (adv. immediately) --
    kabud (adj. only)`, with no translatable PAM-FIL concept at all). The
    other 6 Iso (word-level) domains (`BodyParts`, `Kinship`, `Ordinal`,
    `Time`, `Weather`, `Educ`) together yielded 12 pairs, held to a
    stricter bar than the sentence domains: only same-wordform/shared-root
    cognates, or (for `Ordinal`) an unambiguous shared numeric value --
    never a same-domain vocabulary guess. This deliberately avoided
    repeating this project's own known error class: PAM `Bucung-bucung`
    ("ankle") was *not* matched to FIL `galáng-galangán`, even though
    superficially tempting, because Phase 1's user adjudication already
    established that word means "wrist," and this specific list has no FIL
    word for "ankle" at all.
  - **Honest scope conclusion**: 40 pairs is the final total after every
    identified candidate domain was processed -- toward the lower end of
    this session's own earlier 60-90-pair estimate, mostly because the ten
    `_Set02`/`_Set03`/`TGLNEW_*` files (400+440 slots, the largest
    shared-name block in the archive) turned out non-parallel and because
    word-level matches were screened conservatively. Far short of the
    original mandate's ~13,000-pair training-scale target, but a
    categorically different quality tier than anything found before in
    this project (`translation_gold_v1`'s best case was 8 distinct correct
    pairs from 250 candidate rows). Framed as a candidate small held-out
    gold *evaluation* set (closer in spirit to the ~1,300-pair aligned-test
    reference scale already in this file's Open risks section than to the
    13,000-pair training target), not as training-scale data. The
    realistic path to training-scale PAM-FIL data remains a separate,
    unresolved strategic question. See
    `experiments/parallel_extraction_v1/reports/parallel-extraction-summary.md`
    for the complete domain-by-domain accounting.
- 2026-08-26 - Second-round user adjudication of the `F` tier (97
  morphology rows flagged as conflicting with either this project's own
  existing v2/v4 analysis or with prior `internet_root_reconciliation_v1`
  evidence, see the next Decisions entry) is now **complete**: across two
  passes (a 31-row sample, then the remaining 66 rows pasted in full at the
  user's request), the user gave a specific verdict on every one of the 97
  rows. Recorded additively as a third judgment layer in
  `experiments/morphology_gold_v1/reports/user-adjudication-2026-08-25.csv`
  (97 data rows, one per surface, no duplicates -- verified), not merged
  into the mechanical tiers so all three views (candidate dataset, existing
  v2/v4, user) stay visible.
  - **Final `existing_mismatch` split (19 rows)**: 6 candidate correct, 7
    existing correct/close, 4 both wrong with a deeper true root neither
    pipeline found (e.g. `kakaluguran`'s true root is `lugud` "love", two
    derivational levels below what either automated analysis reached;
    `pakiramdaman`'s is `damdam`/`ramdam` "feel"), 1 candidate correct/close,
    1 unresolved categorization ambiguity (`pasbulan` -- filed under
    "mutual errors" but the user's own stated reasoning matches the
    *existing* analysis exactly; flagged in the CSV, not resolved).
  - **Final `do_not_decompose` split (78 rows) -- the single most important
    number from this round**: only 18/78 (23%) confirmed a genuinely
    monomorphemic word or loanword. 36/78 (46%) were false positives where
    the candidate's original decomposition was actually correct. 19/78
    (24%) needed a *different* root than either "leave it atomic" or the
    candidate implied. 3/78 partial, 2/78 both wrong. **The reconciliation
    experiment's "do not decompose" recommendation, taken at face value,
    would have been the wrong call 77% of the time (60/78)** as a verdict
    on whether to accept the candidate's specific decomposition -- it
    remains a real, useful "found this surface in a dictionary, be
    careful" signal, but must never be read as proof of monomorphemic
    status. Practical consequence for Phase 3: every `F`-tier row (or any
    future row this kind of signal flags) needs its own look; neither
    automated source is a valid tiebreaker on its own.
  - **Four systemic error patterns identified by the user**, useful beyond
    this one dataset since both pipelines make the same mistakes: (1)
    intervocalic `/d/`->`/r/` shift before `-an` not reversed when
    recovering the root (`tulid`->`katuliran` gives root `tulir`, not
    `tulid`; same for `palad`->`kapalaran`, `dusa`->`parusa`); (2) nasal
    assimilation not reversed (`damdam`/`ramdam` surfaces as
    `namdam`/`amdam`/`nalastas` instead of being recovered); (3)
    over-truncation leaving phonotactically invalid consonant clusters as
    the claimed root (`stul`, `lbe`, `ntas`, `nimanm` -- none of these are
    possible Kapampangan root shapes, a checkable red flag independent of
    any dictionary lookup); (4) Spanish loanwords (`capitan`, `pastul`,
    `maestro`) and native monomorphemic words (`tutung`, `tatang`, `tatas`,
    `kawan`) both falsely split into a fictitious root plus a real,
    recognized affix marker string. Patterns 1-3 are concrete candidates
    for a future automated check (reject phonotactically invalid roots; try
    d<->r and de-assimilated-nasal variants before giving up on
    attestation) -- noted, not implemented, in this pass. Full writeup:
    morphology triage summary's "Second-round user adjudication of the `F`
    tier -- complete" section.
- 2026-08-25 - Phase 1 (AI-assisted data triage) executed and
  user-spot-checked, per the phased handoff mandate above. Built two new
  isolated experiment folders, `experiments/translation_gold_v1/` and
  `experiments/morphology_gold_v1/`, each copying its external source CSV
  (and, for morphology, two corroboration lexicons) byte-for-byte into
  `resources/` with a SHA-256 provenance manifest; neither external source
  file nor any existing repo artifact was touched.
  - **MT pairs** (`translation_gold_v1`, source: the 250-row
    `kapampangan_mt_pld_pam_fil_curated.csv`): scored every row by direct
    reading against a documented 0-3 rubric (0 no correspondence, 1 same
    elicitation-domain but wrong specific meaning, 2 plausible partial
    match, 3 confirmed correct translation), plus a separate
    `dictionary_gloss_pair` category (9 rows, homonym-illustration dictionary
    entries, not sentence pairs) -- see
    `experiments/translation_gold_v1/reports/mt-pair-triage-summary.md`.
    Final result after user corrections (below): 10/250 rows correct
    translation (8 distinct pairs), 10/250 plausible partial, 110 same-domain
    wrong-specific, 111 no correspondence, 9 dictionary glosses. Confirms the
    dataset-audit's "not usable parallel data" conclusion at the row level,
    but surfaced a more useful finding: 12 rows carry concrete, independently
    verifiable evidence that several later blocks (weather, greetings,
    questions, economic news, proverbs) are *shifted/shuffled* rather than
    randomly cross-matched -- e.g. row 89's source is wrongly paired but row
    91 has the identical source correctly paired, and row 90's wrong target
    is very plausibly row 89's true match. At least 4 more independent
    instances follow the same pattern (rows 206/207/233, 213/225, the
    236/245/247/249 proverb block, 242/243/246/250). This is a concrete,
    actionable lead for Phase 2's real alignment methodology (a
    similarity/embedding-based match against the full target pool, not
    row-position cross-matching) -- recorded, not acted on, in this pass.
  - **Morphology** (`morphology_gold_v1`, source: the 650-row
    `kapampangan_morph_annotated_dataset.csv`): scored every row against
    three mechanical signals (lossless surface reconstruction; root
    attestation in the v2 lexicon or two external lexicons; affix-marker
    recognition against Table 1 + v4's documented additions) -- see
    `experiments/morphology_gold_v1/reports/morphology-triage-summary.md`.
    Initial result: 621/650 rows (95.5%) reconstructed losslessly and
    cleared at least one corroboration signal; 28 needs-review rows mostly
    shared one pattern (`pe-`/`pama-`/`makapa-`/`pami-` prefixes plausible
    in Kapampangan but not yet in v4's rule inventory -- see the next
    Decisions entry for what a future rule-expansion pass on these would
    need); 1 genuine structural defect (`kapamisanan`'s own
    `morph_segments` field doesn't reconstruct its surface).
  - **User spot-check found a real blind spot**, not just anecdotal
    disagreement: reviewing a stratified sample, the user identified that
    several Tier-A/B rows had reused an independently-attested root string
    that was nonetheless the *wrong* root for that specific word (e.g.
    `mamangan` analyzed as `ma~mang+an` with root `mang`, when the correct
    analysis is `ma + mangan`, root `mangan` -- and this project's own
    existing v2/v4 system *already agrees* with the correction, a direct
    internal contradiction this triage's original method could not detect
    since it only checked whether the claimed root string appeared
    *somewhere*, not whether it was the *right* root for *that* word).
    Other confirmed corrections: `tatang`/`pasbul`/`parang` are
    monomorphemic words wrongly split into root+affix (`tang`/`sbul`/`rang`
    are not real roots); `pamanalastas`'s root should be `talastas` (nasal
    assimilation absorbed the `t`), not `nalastas`; `kapamisanan`'s likely
    true root is `pisan` ("cousin"), not `pamis`; `makapatulug` was actually
    correctly analyzed (composite `maka-` + `pa-` + `tulug`), just
    under-recognized by the triage's exact-string affix check. The user
    also flagged two MT-pair errors caused by this session's own incorrect
    claims about Kapampangan/Filipino vocabulary (not the source data's
    fault): `Bucung-bucung` (ankle) was wrongly scored as matching
    `galáng-galangán`, which is Filipino for *wrist*, not ankle (Filipino
    for ankle is `bukung-bukong`); and a sentence using `seli` was
    misread as containing a cognate of `susi` ("key") when `seli` actually
    means "bought" (root `sali`).
  - **The user pointed to
    `D:\Coding\thesis\pdf-dls\ilide.info-kapampangandictionaryamongsamson-1-pr_8a0f2e64d024628a4ab7b876563dc425.pdf`**
    (the Samson 2011 Kapampangan dictionary) to verify these words against.
    That PDF turned out to already be a cited source in this repository:
    it is the exact file `experiments/internet_root_reconciliation_v1/`
    (an earlier session's experiment, not previously cross-referenced by
    this triage) already used as `samson2011` in a page-cited reconciliation
    of the *entire* 143,529-word-type training inventory against Forman
    (1971), the Bergaño/Samson 1732 translation, Samson (2011), the ACD, and
    Kaikki/Wiktionary
    (`experiments/internet_root_reconciliation_v1/reports/word-evidence.csv`).
    Every one of the user's corrections above is independently confirmed by
    that pre-existing evidence: `mangan`/`pangan`/`talastas`/`pasbul`/
    `parang`/`tatang`/`pisan`/`sali` are all independently attested roots or
    headwords in Forman/Bergaño/Samson; `mang`'s only attestation is a
    *weaker* community-Wiktionary-only entry (likely an unrelated homograph,
    a title/particle, not "to eat"); `nalastas` and `pekapun`/`kapamisanan`
    as whole surfaces have zero source match anywhere in the reconciliation.
    Lesson: this triage should have cross-referenced that existing
    reconciliation evidence from the start rather than only checking a
    narrower v2-lexicon-plus-two-external-lexicons signal built from
    scratch for this pass.
  - **Fixed, not just noted**: added a fourth signal,
    `reconciliation_conflict`, to `triage_morphology.py` that cross-checks
    each row's exact surface against `word-evidence.csv` and flags a
    conflict when either (a) this project's own existing v2/v4 system
    already accepts a *different* root for that exact surface, or (b) the
    reconciliation experiment explicitly recommends against decomposing
    that surface at all (`decision: lexically_attested_unresolved`). This
    signal overrides all others. Re-running moved 97/650 rows (14.9%) --
    almost all previously in A/B -- into a new `F_conflicts_with_reconciliation_evidence`
    tier: 19 are direct contradictions with this project's own existing
    accepted analysis (like `mamangan`), 78 are words the reconciliation
    experiment already flagged as better left undecomposed (like
    `tatang`/`parang`/`balayan`/`katuliran`). Final tiers after this fix:
    220 A / 306 B / 26 C / 1 D / 97 F. Also fixed the two MT-pair rubric
    scores directly in `reports/mt-pair-rubric-scores.tsv` (marked
    `USER-CORRECTED`, original score preserved in the note text, not
    silently overwritten) and re-ran `triage_mt_pairs.py`.
  - Both corrections are recorded as additive fixes with full audit trails
    (original AI judgment plus correction reasoning, not silent edits),
    matching this project's established silver/AI-triaged discipline. Phase
    1 is not yet marked fully closed -- see the corresponding Plan checklist
    item above and Open risks below.
- 2026-08-25 - Added a Colab notebook protocol to the handoff mandate, per
  user request. Clarified first (user asked directly): the next session
  writes `.ipynb` files but cannot execute them -- Claude Code has no access
  to Colab's remote GPU runtime, only the local filesystem/shell. Driving
  Colab via the browser tool is technically possible but explicitly ruled
  out for this use case (unreliable, bad fit for a multi-hour run the user
  needs to walk away from). Protocol: every time a notebook is handed off
  (Phases 4-6), the session must stop and post a plain-language summary in
  chat *before* telling the user to run it -- what each phase does, exactly
  what data/weights get uploaded or downloaded and from where, GPU tier and
  why, a time estimate, and where the output lands -- specifically so the
  user is never in a position of running a notebook without knowing what it
  does first.
- 2026-08-25 - Finalized the handoff-prompt decisions for the next session's
  full-development-authority mandate (build gold standard, select a
  vocab/penalty/dropout config, integrate real NLLB-200, produce real
  BLEU/chrF++):
  - **Authoritative thesis document**: user specified
    `D:\Coding\thesis\G4-THESIS-PROPOSAL-REVISED (1).pdf` (note the "(1)"
    and the space before it -- exact filename, placed the same day). This
    supersedes the earlier `D:\Downloads\G4-THESIS-PROPOSAL-REVISED.pdf`
    a past session checked v4 against (2026-08-22 Decisions entry below);
    re-verify anything from that prior check still holds against this file
    rather than assuming they're identical.
  - **Cloud training**: fine-tuning/evaluation moves to Colab notebooks
    (suggest `colab_notebooks/` in this repo), not local GPU. Matches this
    project's own original v1-era design intent (its Validation log records
    a Colab notebook alongside "no model downloaded or trained" locally).
    Local GPU VRAM was never confirmed, so this sidesteps that unknown
    entirely. Phases 1-3 (data triage, PLD extraction, vocab/config
    selection) stay local; only Phase 4 onward (real NLLB weights,
    fine-tuning, evaluation) moves to Colab.
  - **polytranslator.com scope**: expanding the *static dictionary* scrape
    (`/dictionary/kapampangan/`, `/dictionary/kapampangan-to-english/`) is
    authorized (user has emailed the site; robots.txt allows crawling).
    The *live translator widget*
    (`polytranslator.com/kapampangan/#src=pam_Latn&tgt=tgl_Latn`) is
    explicitly NOT to be scraped/automated: it is rate-limited ("20/20
    today", no signup) and advertises 390+ languages, strongly suggesting
    a generic multilingual MT backend with Kapampangan added rather than a
    bespoke PAM-FIL system -- automating around its rate limit would be a
    ToS circumvention regardless of this mandate's scope, and even manual
    use of its output should never be treated as gold/reliable silver (an
    opaque third-party tool's guess, not reviewed ground truth). Manual,
    non-automated spot-checking by the user (within the 20/day limit) for
    diagnostic curiosity only is fine.
  - **Which MorphBPE condition is "the" thesis comparison against NLLB**:
    the user chose the **paper-aligned (hard-constrained,
    `ConstrainedBPETrainer`) condition only** for the Phase 5 headline
    integration, explicitly deferring the weighted-penalty and
    stochastic-dropout extensions to future testing (record them here, do
    not integrate them with NLLB in this pass). This has a concrete
    consequence: **v4 currently has no such condition** -- it was replaced
    by the `plain`/`penalty-1/2/4/8` weighted grid in the 2026-08-21
    rebuild (see that Decisions entry: "This did not create a new
    experiment folder; experiments/expanded_morphology_v4/ now trains
    plain + penalty-1/2/4/8 instead of plain + morphbpe"). Before Phase 5,
    the new session must add a hard-constrained `ConstrainedBPETrainer`
    condition trained on v4's own expanded-morphology resegmented stream
    (`runs/prepared/training-stream.jsonl`) as a new, additive artifact
    family inside `experiments/expanded_morphology_v4/artifacts/` --
    without touching or replacing `plain`/`penalty-*`/`stochastic-*`/
    `unigram-ablation`, matching this project's absolute consistency on
    never removing or overwriting an existing artifact family. This gives
    the NLLB integration the most linguistically complete morphology
    coverage (v4's full affix/circumfix/reduplication rule set) combined
    with the literal, unmodified paper algorithm, rather than falling back
    to an older, less complete experiment's (v1/v2) paper-aligned
    condition.
- 2026-08-25 - Read-only dataset audit of `D:\Coding\thesis` and
  `D:\DevTools\KapampanganTokenizer` (external to this repo), done ahead of
  a handoff prompt authorizing full translation-integration work, per user
  request ("if there [is] no sufficient data comeback and ask me again
  what to do"). Nothing in either location was modified. Findings:
  - **No usable PAM-Filipino parallel corpus exists anywhere checked.**
    `D:\Coding\thesis\curated_research_dataset\kapampangan_mt_pld_pam_fil_curated.csv`
    (250 rows, `quality_tier: medium`, `needs_alignment_review`) turns out
    to be auto-generated cross-matches within the same PLD elicitation-list
    domain (e.g. "Cayucut" [a body-part term] paired with "balunbalunan"
    [Filipino "gizzard"]) -- not real translations. Its own
    `alignment_pool.csv` (16 rows) is *group-level* (whole word lists per
    domain, unaligned item-by-item), not sentence pairs.
    `D:\DevTools\KapampanganTokenizer\kapampangan-general-corpus-v1\data\parallel-pam-tgl.csv`
    (45 rows -- almost certainly the exact "45 Tagalog-labeled pairs"
    already tracked below as insufficient) turns out to be **mislabeled**:
    both the `pam_text` and `target_text` columns contain Tagalog text.
    `parallel-pam-eng.csv` (2,484 rows) is noisy OCR dictionary fragments
    (e.g. `"like animal. | | the soft, warm leather (paganahn)..."`), not
    sentence-aligned translations.
  - **No completed morphology gold standard either.**
    `D:\Coding\thesis\datasets\kapampangan_morph_annotated_dataset.csv`
    (650 rows) is 576/650 explicitly `medium confidence... review against
    native-speaker judgment... for gold training` -- same silver/AI-curated
    status this project has held every other lexicon/morphology candidate
    to.
    `D:\DevTools\KapampanganTokenizer\dataset-intake\human-review\gold-annotation-pilot.csv`
    (500 rows) is a **pilot template with every `annotator_1_*`/
    `annotator_2_*`/`adjudicated_*` column empty** -- scaffolded, never
    actually annotated. `D:\DevTools\...\groupmate-general-dataset-v1\csv\`
    is an empty directory.
  - **What is real and usable now:**
    `D:\DevTools\KapampanganTokenizer\kapampangan-general-corpus-v1\data\{train,validation,test}.csv`
    is a genuine **monolingual** Kapampangan corpus (90,184 / 9,633 / 9,295
    rows) with a documented 80/10/10 split, seed `20260816`, and a
    `DATASET_CARD.md` (`local_experimental_research_dataset`, "Human
    validation: not claimed", "Public redistribution clearance: not
    claimed" -- same unresolved-rights posture this project already treats
    every other external source with). Useful for tokenizer-level
    work (finally enables real vocab-size/penalty/dropout selection on a
    genuine held-out split), not for translation.
  - **The one real path to a genuine parallel corpus**:
    `D:\Coding\thesis\curated_research_dataset\README_pld_kapampangan_datasets.md`
    documents 63,418 raw PAM entries / 51,020 raw FIL entries parsed from
    the Philippine Languages Database, almost entirely unprocessed, inside
    `D:\Coding\thesis\1773845964108-up-dsp-pld.tar.gz` (**48GB**, not yet
    extracted by any session). Building a real aligned corpus from this
    needs a new extraction/alignment pipeline, not a quick pull of
    something that already exists.
  - User's decision: combine (1) AI-assisted scoring/filtering of the
    existing small candidate pools (the 250-row MT curated set, the
    650-row morphology set) with a user spot-check of a sample, to get an
    initial usable set quickly, **and** (2) a real extraction/alignment
    pipeline against the raw 48GB PLD archive for actual scale. Neither
    has been started; see the handoff prompt drafted for the next session
    and the corresponding Open risks entry below.
- 2026-08-22 - User asked to remove `AGENT_CONTEXT.md` from the restore-point
  commit (`a0ea705`) after it. Since the commit was local-only (1 commit
  ahead of `origin/feat/kapampangan-morphbpe`, confirmed via `git status -sb`
  before acting), rewrote it safely: stashed the pending stochprop/
  stochastic-MorphBPE work (`git stash push -u`), `git rm --cached
  AGENT_CONTEXT.md` against the now-clean working tree, `git commit --amend`
  (new hash `619d8bd`, 590 files vs. the original 591), then restored the
  stashed work. The stash pop hit a modify/delete conflict (expected, since
  the commit's tree changed under it) resolved by keeping the stash's
  content and re-untracking the file. `AGENT_CONTEXT.md` remains present on
  disk with every edit made since, just outside git history/the index --
  this file itself documents that state, so future sessions reading it
  should expect `git status` to show it as `??`, not tracked.
- 2026-08-22 - **Real bug, caused by the above git surgery, not by any code
  change**: `git stash pop` silently corrupted the 12 `stochastic-p4-d0.1`/
  `d0.2` artifact directories (both `candidates/` and `determinism-rebuild/`,
  all three vocab sizes) -- their checksums stopped validating
  (`validate_artifact_files` raised `artifact checksum inventory mismatch`
  the next time `allprop`/`stochprop` tried to load one). Root cause:
  `core.autocrlf` is `true` globally on this machine (pre-existing, not
  something this session set -- confirmed via `git config --get
  core.autocrlf`), and this repository had no `.gitattributes` overriding
  it. `git stash pop` performs a checkout-style write, which converted
  these LF-only JSON files (written by `write_json`'s explicit
  `newline="\n"`) to CRLF, changing their bytes and invalidating the
  SHA-256 checksums recorded in each `checksums.sha256` at training time.
  Confirmed via a direct byte scan (46,206 CRLF / 0 bare LF in the affected
  `merges.json`) and by checking `git diff` showed no difference (git
  normalizes CRLF back to LF for comparison, which is exactly why this class
  of corruption is invisible to `git diff` and easy to miss). Scope
  confirmed narrow: only the 12 directories that were in the stash were
  affected; `plain`, `penalty-4`, and `unigram-ablation` (committed before
  the stash, never touched by it) all still validated cleanly.
- 2026-08-22 - Fixed the checksum corruption two ways: (1) re-ran
  `train_stochastic_morphbpe.py` to regenerate the 12 directories fresh
  (deterministic training, verified the new run's report fingerprints
  --training `0e94e635...`, runtime `7e590ff6...` -- exactly matched the
  original pre-corruption run, so this was a pure byte-level repair, not a
  re-derivation with different results); (2) added `.gitattributes` marking
  every experiment's (and the top-level) `artifacts/` tree as `-text`, so
  no future checkout-style git operation (stash pop, checkout, reset, a
  fresh clone) can silently corrupt these checksum-validated files again.
  This is a genuine, repo-wide latent risk this session uncovered, not
  specific to the stochastic conditions -- any artifact directory could hit
  the same failure mode if it ever went through a git checkout-style
  operation, which just happened not to have occurred before in this
  project's history (artifacts were always freshly written by a Python
  script and `git add`ed directly, never checked back out). Did not touch
  `core.autocrlf` itself (global git config, out of scope for this session
  to change) -- `.gitattributes` is the standard, correct fix for exactly
  this class of problem and doesn't require it.
- 2026-08-22 - Added `allprop`, an installed CLI command combining every
  condition in one call (`allprop <6k|8k|16k> ["text"]`, default
  `misamban`): NLLB-200, Unigram ablation, Plain BPE, MorphBPE penalty-4,
  and both stochastic-dropout conditions, plus the combined corpus-wide
  boundary-F1/MCF1 block (pulled from
  `unigram-ablation-boundary-metrics.json` for plain/penalty-4/unigram and
  `stochastic-morphbpe-runtime-evaluation.json` for the two stochastic
  conditions -- NLLB has none, not trained on this corpus). Building it
  required zero retraining: every condition it compares was already trained
  by earlier scripts this session; `allprop` only loads existing artifacts
  and encodes the given text. New functions in `cli.py`:
  `_all_conditions_paths`, `_compare_all_conditions`,
  `_print_all_conditions_comparison`, `_all_conditions_cached_metrics`,
  `_print_all_conditions_cached_metrics`, `build_allprop_parser`,
  `allprop_main`; registered as `allprop =
  "kapampangan_morphbpe.cli:allprop_main"` in `pyproject.toml`.
- 2026-08-22 - Added `stochprop`, an installed CLI command with the same
  shape as `v4prop`/`v3prop` (`stochprop <6k|8k|16k> <0.1|0.2> ["text"]`,
  default text `misamban`), per explicit user request after they asked how
  to run the stochastic-dropout work interactively (only the batch
  `train_stochastic_morphbpe.py` script existed before this). Prints Plain
  BPE, MorphBPE penalty-4, and the stochastic condition side by side, then
  the cached boundary-F1/MCF1 block (reusing `_v4_runtime_report` for the
  plain/penalty-4 numbers and a new `_stochastic_ablation_report` for the
  stochastic numbers), mirroring `v4prop`'s/`nllbprop`'s exact printed
  contract and degrade-gracefully-if-report-missing behavior. New functions
  in `cli.py`: `_stochastic_paths`, `_compare_stochastic_morphbpe`,
  `_print_stochastic_comparison`, `_stochastic_ablation_report`,
  `_stochastic_cached_metrics`, `_print_stochastic_cached_metrics`,
  `build_stochprop_parser`, `stochprop_main`; registered as `stochprop =
  "kapampangan_morphbpe.cli:stochprop_main"` in `pyproject.toml`. Unlike
  `nllbprop`, this needed no new tokenizer-loading adapter: the stochastic
  artifact is a real `RuntimeTokenizer`-protocol artifact (trained through
  this project's own `export_tokenizer_artifact` pipeline), so it reuses
  the existing `_encoding_output`/`load_runtime_tokenizer` path directly,
  same as `plain`/`penalty-*`.
- 2026-08-22 - User asked which of four proposed architectural upgrades to
  MorphBPE (stochastic dropout, morph-first pre-segmentation, canonical
  allomorph normalization, Viterbi/DAG decoding) were worth building,
  weighed against paper alignment. Assessment: pre-segmentation is already
  built (`comp`/`prop2`/`v2prop2`, deliberately not the primary condition
  since it makes inference lexicon-dependent); canonical allomorph
  normalization was rejected as conflicting with this project's own
  standing "lossless reconstruction" and "no unreviewed spelling rewrite"
  rules (2026-08-16 decision) and would need its own linguist-adjudicated
  evidence process, same weight as the v2 lexicon build; stochastic
  dropout and Viterbi decoding were both assessed as buildable extensions
  if clearly labeled as new conditions, not variants of the paper's own
  algorithm. User chose to build stochastic dropout now, hold off Viterbi
  decoding, and asked for a git restore-point commit before touching v4 --
  see the next two entries.
- 2026-08-22 - Before this next round of changes, committed everything
  staged from this session and prior sessions as restore-point commit
  `a0ea705` ("Checkpoint: restore point before stochastic MorphBPE
  regularization"). While preparing that commit, found and fixed two
  pre-existing repo-hygiene issues unrelated to today's work: `.hypothesis/`
  (pytest-hypothesis's local example-database cache, 34 files, never meant
  to be version-controlled) was partially staged and partially untracked --
  removed from the index and added to `.gitignore`; two v4 test files
  (`test_expanded_morphology_v4.py`, `test_expanded_morphology_v4_metrics.py`)
  were untracked despite being referenced throughout this file's own
  test-count history -- staged and committed. Verified no secrets in the
  other pre-existing staged diffs (docs/MORPHOLOGY_SPEC.md,
  runtime/kapampangan_morphbpe_runtime/tokenizer.py,
  src/kapampangan_morphbpe/artifact.py, README.md) before committing.
- 2026-08-22 - Implemented `StochasticWeightedMorphBPETrainer`
  (`src/kapampangan_morphbpe/stochastic_bpe.py`): `WeightedMorphBPETrainer`'s
  existing penalty score, plus train-time-only stochastic dropout of
  individual allowed (never boundary-crossing) merge occurrences, drawn
  from a seeded `random.Random` in a fixed deterministic traversal order.
  The exported artifact is standard, fully deterministic, lexicon-free BPE
  inference -- identical in kind to every other condition in this
  repository; only how the merge table was learned differs. Explicitly
  labeled as a new thesis extension, not Asgari et al. (2025)'s algorithm
  nor a literal reproduction of BPE-dropout/Unigram sampling. A duplicate
  merge-rule bug was caught during design (a leftover dropped occurrence of
  an already-learned pair getting reselected in a later round would log a
  redundant, functionally dead-weight `MergeRule`) and fixed by only
  logging a rule when the resulting token is genuinely new -- verified with
  `test_duplicate_merge_from_leftover_dropout_occurrences_is_not_double_logged`.
  A defensive `_MAX_STALLED_ROUNDS` cap (10,000) guards against a
  pathological/misconfigured `dropout_rate` stalling training forever
  instead of failing loudly; verified with a monkeypatched
  always-drop RNG test.
- 2026-08-22 - A real bug was found training on the full v4 corpus (not
  caught by unit tests on small synthetic corpora): an early version of
  `_apply_allowed_pair_with_dropout` treated any protected-position match
  of a selected "allowed" pair as a fatal `AssertionError`. This is wrong
  -- the same `(left, right)` pair can legitimately occur at one allowed
  position and one protected position within the same word (verified
  concretely with `abcab` + a protected boundary at 4: `(a,b)` is allowed
  at positions 0-1 but crosses the boundary at positions 3-4). The correct
  behavior, matching `weighted_bpe.py`'s own `_apply_allowed_pair`, is to
  silently leave the protected occurrence unmerged, not raise. Fixed and
  locked in with a permanent regression test
  (`test_same_pair_allowed_at_one_position_and_protected_at_another_in_one_word`).
  This is a concrete instance of this project's own repeated experience
  (see the 2026-08-21 v4 defect entries) that full-corpus dry runs catch
  real bugs synthetic unit tests miss, at this project's own established
  scale (143,665 types / 3,182,053 occurrences).
- 2026-08-22 - Trained `stochastic-p4-d0.1`/`stochastic-p4-d0.2`
  (`train_stochastic_morphbpe.py`) at `crossing_penalty=4` (this
  experiment's established representative mid-grid choice), seed
  `20260822` (fixed, documented -- this session's date, not tuned), at all
  three vocabulary sizes, on the same morphology-resegmented stream
  `penalty-*` already trains on. Two independent in-memory builds and a
  real determinism-rebuild artifact comparison were both byte-identical at
  every size/dropout_rate; before/after hashing confirmed no existing v4
  artifact (`plain`, `penalty-1/2/4/8`, `unigram-ablation`) was touched.
- 2026-08-22 - User noticed the Unigram ablation looked morphologically
  "more accurate" than MorphBPE on 3 hand-tried sentences (`Makisamba tamu
  king pisamban abak.` -> Unigram correctly isolates `Maki + samba`, both
  BPE conditions wrongly split `Mak + is + amba`) and asked why. Explained
  the likely mechanism (BPE's greedy, sequential, corpus-wide-frequency
  merge order vs. Unigram-LM's global EM-based likelihood pruning, which
  tends to reward reused substrings -- i.e. real morphemes -- without any
  morphological supervision) but flagged this was only 3 anecdotes, with a
  known counter-example already on hand (`Sumulat`/`Dumalan`: MorphBPE
  correctly isolates the `-um-` infix, Unigram does not). Built
  `evaluate_unigram_ablation.py` (per explicit user confirmation) to check
  this as a real corpus-wide number instead of impressions from a few
  sentences -- see the next entry for the actual result, which complicates
  the initial "Unigram is more accurate" impression considerably.
- 2026-08-22 - `evaluate_unigram_ablation.py` result (silver, against this
  experiment's own resegmentation audit/morphology index, same gold source
  already used for plain/penalty -- not independent gold): on the standard
  **boundary F1** metric (exact protected-position match), MorphBPE beats
  the Unigram ablation decisively and increasingly with penalty at every
  vocabulary size -- e.g. at 8,192: Unigram 0.4363 vs. plain 0.2325, penalty
  1/2/4/8 = 0.4470/0.5065/0.5867/0.7023. So the corpus-wide picture does
  **not** support "Unigram is generally more accurate than MorphBPE" --
  the 3 examples the user found were most likely instances of MorphBPE's
  already-documented failure mode (an unprotected, corpus-wide-frequent
  merge outranking the penalty for that specific word), not evidence of a
  general Unigram advantage. Interestingly, the Unigram ablation's boundary
  *precision* (0.55-0.57 across sizes) is higher than MorphBPE's at every
  penalty except 8 -- it just has much lower *recall* (0.28-0.40, falling
  further as vocabulary size grows), consistent with Unigram's tendency to
  keep fewer, larger pieces (lower fertility) rather than the many small
  morpheme-sized pieces MorphBPE's protected boundaries force. On
  **MCF1** (a different, arguably more generalization-oriented measure:
  does a shared morpheme get a shared token, corpus-wide, not just an exact
  boundary-position match), the Unigram ablation is genuinely competitive
  with, and sometimes *beats*, MorphBPE at low-to-moderate penalties purely
  from its unsupervised objective -- e.g. at 8,192: Unigram 0.2199 vs. plain
  0.1414, penalty 1/2/4 = 0.1788/0.1989/0.2168 (Unigram beats all three),
  only losing to penalty 8's 0.2600. Same pattern at 6,080 and 16,384. Full
  table in `reports/unigram-ablation-boundary-metrics.md`.
- 2026-08-22 - Added `nllbprop`, an installed CLI command with the same
  shape as `v4prop`/`v3prop` (`nllbprop <6k|8k|16k> <1|2|4|8> ["text"]`,
  default text `misamban`), per explicit user request, for ad hoc
  single-sentence checks without re-running the batch
  `nllb_baseline_report.py`. Prints all four conditions (NLLB-200, the
  Unigram ablation, Plain BPE, MorphBPE at the given penalty) with
  word-token counts, grouped pieces, and fertility, plus a one-line
  reminder that NLLB is encode-time-only and the ablation is not NLLB's own
  tokenizer. New functions in `src/kapampangan_morphbpe/cli.py`:
  `_nllb_paths`, `_load_hf_tokenizer_class`, `_nllb_word_spans`,
  `_spans_overlap`, `_nllb_token_rows`, `_unigram_ablation_token_rows`,
  `_compare_nllb_baseline`, `_print_nllb_comparison`,
  `build_nllbprop_parser`, `nllbprop_main`; registered as `nllbprop =
  "kapampangan_morphbpe.cli:nllbprop_main"` in `pyproject.toml`. This
  required extending `train_unigram_ablation.py` to train all three
  vocabulary sizes (6,080/8,192/16,384, was only 8,192) so `nllbprop` could
  offer the same size choice as `v4prop`; all three trained successfully
  (~14s each) with the existing before/after preservation gate passing.
- 2026-08-22 - Extended `nllbprop` to also print the
  `evaluate_unigram_ablation.py` corpus-wide boundary-F1/MCF1 block after
  its live per-sentence comparison, mirroring exactly how `v4prop` prints
  its own cached boundary-F1/MCF1 block from `reports/runtime-evaluation.json`.
  New functions `_nllb_ablation_report`, `_nllb_cached_metrics`,
  `_print_nllb_cached_metrics` in `cli.py`; degrades silently (no extra
  output, no failure) if `evaluate_unigram_ablation.py` has not been run yet,
  matching `v4prop`'s own degrade-gracefully contract.
- 2026-08-22 - The `tokenizers`/`huggingface_hub` import in `cli.py` is
  function-local (inside `_load_hf_tokenizer_class`), not a module-level
  import, specifically so every other installed command (`prop`, `comp`,
  `v4prop`, etc.) keeps working without the optional `nllb-baseline` extra
  installed. Only invoking `nllbprop` itself requires it, and does so with a
  clear message pointing at `uv pip install -e ".[nllb-baseline]"` rather
  than a bare `ImportError` traceback.
- 2026-08-22 - User asked whether NLLB's tokenizer should be retrained on
  Kapampangan "to make it fair" against the native-NLLB comparison. Answer:
  no, not by replacing the native-NLLB comparison -- the thesis proposal
  explicitly specifies the *pretrained, native* NLLB-200 tokenizer as the
  baseline (Scope and Limitation, p.15), and retraining it would answer a
  different question (how well would a from-scratch Kapampangan tokenizer
  using NLLB's algorithm do) than the one the thesis asks (how does an
  off-the-shelf multilingual tokenizer, never exposed to Kapampangan, cope
  with it). Instead, with explicit user confirmation, built a controlled
  ablation that isolates the confound without changing the native-NLLB
  comparison: `train_unigram_ablation.py` trains a fresh SentencePiece-style
  Unigram-LM tokenizer (via `tokenizers.trainers.UnigramTrainer`, already
  installed for the NLLB report -- no separate `sentencepiece` package
  needed) on this project's own corpus, at the same vocabulary size (8,192)
  and over the same character inventory/special tokens as the local
  Plain-BPE/MorphBPE conditions. This isolates the Unigram-LM-vs-BPE
  algorithm effect from NLLB's vocabulary-size (256,204 vs. 8,192) and
  multilingual-corpus-exposure confound. It is explicitly NOT NLLB's
  tokenizer (SentencePiece/Unigram models cannot be fine-tuned, only trained
  from scratch) and is labeled as such everywhere it appears
  (`not_nllb_tokenizer: true` in its manifest, repeated disclaimers in the
  README and report).
- 2026-08-22 - Discovered the `tokenizers` library's `UnigramTrainer` is not
  byte-reproducible across independent runs on identical input, unlike every
  other trainer in this repository (this project's own `ConstrainedBPETrainer`/
  `WeightedMorphBPETrainer` use explicit, code-reviewed tie-breaking rules and
  have always been verified via two-independent-build hash equality). Tested
  both default (multi-threaded) and `RAYON_NUM_THREADS=1` (single-threaded);
  both produced different `tokenizer.json` content across two runs on the same
  3,182,053-occurrence stream, ruling out simple thread-scheduling
  nondeterminism as the sole cause. Decision: proceed anyway (this is an
  illustrative ablation, not a primary/selected artifact), freeze one trained
  instance as the artifact, and disclose the limitation explicitly in the
  artifact manifest (`reproducibility` field), README, and report, rather than
  silently presenting it with the same reproducibility bar as every other
  artifact in this repo.
- 2026-08-22 - Trained the Unigram ablation on
  `experiments/expanded_morphology_v4/runs/prepared/plain-training-stream.jsonl`
  (the exact same stream Plain-BPE trains on: 143,665 word types, 3,182,053
  occurrences, 1,588-character inventory) with the tokenizer's own
  normalizer/pre_tokenizer disabled, feeding each stream surface exactly
  `frequency` times -- mirroring exactly how `ConstrainedBPETrainer` consumes
  the same stream (each surface is already an atomic pretoken; nothing should
  be re-split before subword training). At inference/report time, text is
  pretokenized by this project's own `pretokenize()` first and each pretoken
  segment is encoded independently, matching how the local Plain-BPE/MorphBPE
  runtime never merges across a word/whitespace/punctuation boundary (unlike
  NLLB's own Metaspace pretokenizer, which folds the leading space into the
  following word piece).
- 2026-08-22 - Fetched the real pretrained NLLB-200 tokenizer with explicit
  user confirmation, unblocking the previously-tracked gap (see prior
  "Open risks" entry). `facebook/nllb-200-distilled-600M`, pinned to commit
  `f8d333a098d19b4fd9a8b18f94170487ad3f821d`, license `CC-BY-NC-4.0`, fetched
  via `huggingface_hub.snapshot_download` with `allow_patterns` restricted to
  `tokenizer.json` (17,331,176 bytes), `sentencepiece.bpe.model` (4,852,054
  bytes), `special_tokens_map.json` (3,548 bytes), and `tokenizer_config.json`
  (564 bytes) -- confirmed by comparing downloaded file sizes against
  `HfApi.model_info(files_metadata=True)` before download. The ~2.4GB
  `pytorch_model.bin` weights were never requested or downloaded. Per user
  instruction ("save it somewhere in this directory also"), files were saved
  under `experiments/expanded_morphology_v4/resources/nllb-tokenizer/`, but
  that directory is `.gitignore`d and not committed: NLLB-200's CC-BY-NC-4.0
  license makes redistribution rights the same open question this project
  already treats the OCR source books with (see the recurring "Public
  redistribution rights remain unresolved" risk). Only the small provenance
  manifest (`resources/nllb-tokenizer-manifest.json`: revision, per-file
  SHA-256) is tracked, matching the existing OCR-source policy exactly.
- 2026-08-22 - Built the first tokenizer-level comparison against the
  thesis's actual specified baseline (native NLLB-200 tokenizer, not this
  repo's Plain-BPE control) as a one-off report script,
  `experiments/expanded_morphology_v4/nllb_baseline_report.py`, per explicit
  user decision (extend v4's own `reports/`, no new installed CLI command,
  since NLLB is not retrained on this corpus so there is no size/condition
  matrix to browse interactively). It loads NLLB via the `tokenizers`
  library directly (`Tokenizer.from_file`, no `transformers`/`torch`
  dependency), with the shipped post-processor disabled (it appends a
  generic, per-language-unresolved placeholder special token that only
  `NllbTokenizerFast.src_lang` would normally fill in) to isolate content
  subword pieces for a fair comparison against this project's own
  lexicon-free BPE output. New dependencies `huggingface_hub` and
  `tokenizers` were added as an optional `nllb-baseline` extra in
  `pyproject.toml` (not the default `dependencies` or `dev` group, since
  they are not needed by the package runtime or the test suite) and
  installed into `.venv` via `uv pip install "huggingface_hub>=0.25"
  "tokenizers>=0.20"`.
- 2026-08-22 - Reused this project's own Fertility Rate formula (T/W) for
  all three tokenizers (NLLB, local Plain-BPE, local `penalty-4` MorphBPE at
  vocab 8,192 -- a representative, unselected mid-grid choice) rather than
  inventing a separate metric, so the comparison stays literally the
  thesis's own formula. Since NLLB has no native pretoken concept, its
  word-token attribution for the T/W denominator is approximated by
  character-offset overlap against this project's own word-pretoken spans
  (from `pretokenize()`); documented as an approximation, not exact, in both
  the report and the README.
- 2026-08-22 - Added Morpheme Boundary F1 to `v4prop`'s printed output
  alongside MCF1 (user clarification: only 2 of the paper's 3 tokenizer-level
  metrics were visible in the CLI; boundary F1 was computed and cached in
  `reports/runtime-evaluation.json` since the weighted rebuild but never
  printed). Refactored `cli._v4_morphological_consistency` into
  `cli._v4_cached_metrics` (returns the full cached plain/morph condition
  dicts, not just MCF1 fields) plus two focused printers,
  `_print_v4_boundary_f1` and `_print_v4_morphological_consistency`, each
  gated on its own required keys so either can be silently skipped if not
  yet computed. Each printed block carries an explicit disclaimer: both are
  corpus-wide aggregates from the cached report (not recomputed from the
  typed sentence), and their "gold" is this experiment's own rule-derived
  audit/morphology-index (silver), not independent or human-annotated gold.
  Fertility Rate remains the only metric of the three that is genuinely
  live/per-sentence.
- 2026-08-22 - Checked v4 against the team's actual thesis proposal
  (`D:\Downloads\G4-THESIS-PROPOSAL-REVISED.pdf`, 73 pages, extracted with the
  `pypdf`-equipped bundled runtime since this environment has no PDF
  rasterizer). Findings: (1) Table 1 (p.22) is byte-identical to
  `constants.py` -- confirmed against the source document, not just prior
  session notes. (2) The paper's own MorphBPE description (p.8) says the
  algorithm "prevents token pairs from crossing morpheme boundaries" -- a
  hard constraint, matching `ConstrainedBPETrainer`, not the weighted
  extension; the existing "thesis extension, not Asgari et al.'s unmodified
  algorithm" labeling on the weighted conditions is therefore factually
  required, not just caution. (3) Scope and Limitation (p.15) restricts the
  study to "prefixation, infixation, suffixation, circumfixation and
  clitics" and explicitly excludes "other morphological phenomena" --
  reduplication is not in that list (it is mentioned once, separately, in
  the earlier Literature Review as something the language has generally).
  v4's CV-/V-reduplication and `ka`-full-reduplication rules are therefore of
  uncertain alignment with the literal scope sentence, even though they are
  evidenced by the same grammars the paper itself cites. User is deciding
  whether to keep, drop, or reframe them. (4) The paper defines three
  tokenizer-level metrics (Fertility Rate, Morpheme Boundary F1-Score,
  Morphological Consistency F1-Score/MCF1) but this repository had only ever
  computed the first two -- MCF1 was never implemented anywhere before this
  session. (5) The paper's actual baseline is the existing pretrained
  **native NLLB-200 tokenizer** (a SentencePiece unigram-LM tokenizer, not
  BPE), evaluated through real NLLB-200-Distilled-600M translation runs
  scored by BLEU/chrF++ -- every comparison in this repo instead uses a
  freshly-trained Plain-BPE control on the same corpus. This is a pre-existing,
  already-tracked project-wide gap (see NLLB/translation risk entries below),
  not something v4 introduced or worsened.
- 2026-08-22 - Verified the "unweighted MorphBPE looks like Plain BPE" claim
  with fresh v4-specific data rather than only citing v2/v3's historical
  numbers: trained a one-off unweighted `ConstrainedBPETrainer` condition on
  v4's own resegmented stream at vocab 8,192. Against the resegmentation
  audit: boundary F1 was 0.3346 (constrained) vs. 0.2962 (plain) -- a ~13%
  relative improvement -- and the constrained tokenizer produced
  byte-identical pieces to Plain BPE on 71.7% (4,230/5,897) of audit words.
  This is concrete confirmation of why v3 (and now v4) moved to the weighted
  penalty score instead of stopping at hard non-crossing training. This
  one-off condition was not persisted as a permanent artifact or CLI
  condition; it was a disposable verification build.
- 2026-08-22 - Implemented Morphological Consistency F1-Score (MCF1) as one
  explicit, documented operationalization of the paper's definition (neither
  the paper nor Asgari et al. 2025 specify an exact algorithm): two words
  share a morpheme if their v4 analyses contain the same
  `(kind, underlying-label)` pair; two words share a token if their
  standard-runtime encodings contain an identical piece of length >= 2
  (single characters excluded as noise); TP/FP/FN are computed over word
  pairs by set intersection/difference of morpheme-sharing vs. token-sharing
  pairs, capped at 300 members per group (deterministic prefix, not a random
  sample) to keep pairwise enumeration tractable. `prepare()` now writes
  `runs/segmentations/morphology-index.jsonl` (13,615 accepted/protected
  words with structured morphemes, hash-verified in the segmentation
  manifest); `validate()` computes MCF1 for every condition/size and caches
  it in `reports/runtime-evaluation.json`; `v4prop` reads that cached report
  and prints the plain-vs-selected-penalty MCF1 comparison after its normal
  token-piece comparison, degrading silently (no extra output, no failure)
  if the report is not yet present.
- 2026-08-22 - MCF1 rises monotonically with crossing penalty at every
  vocabulary size, tracking boundary F1's own trend: at 8,192, plain 0.1414
  -> penalty 1 0.1788 -> penalty 2 0.1989 -> penalty 4 0.2168 -> penalty 8
  0.2600; at 16,384, plain 0.1324 -> ... -> penalty 8 0.2915; at 6,080, plain
  0.1375 -> ... -> penalty 8 0.2391. No configuration is selected; this is a
  training-derived silver diagnostic like every other metric in this
  experiment, not independent gold.

- 2026-08-21 - Rebuilt v4 training in place (user request, after observing
  `v3prop`'s weighted penalty succeed where v4's original unweighted
  `morphbpe` condition showed only Plain-BPE-identical splits for
  `misamban`). Replaced the flat, unweighted `morphbpe` condition
  (`ConstrainedBPETrainer`, which only rejects a crossing merge for the one
  occurrence where it crosses) with the same penalty grid `weighted_bpe.py`
  already validated for v3 (1/2/4/8), reusing `WeightedMorphBPETrainer`
  completely unmodified against v4's own resegmented stream in place of v2's.
  Root cause confirmed by inspecting `merges.json`: `m+is->mis` (rank 360 at
  8,192) was learned from unprotected occurrences of that pair elsewhere in
  the corpus, then reapplied inside `misamban` at standard runtime, which has
  no memory that this specific occurrence was protected during training.
  This did not create a new experiment folder; `experiments/expanded_morphology_v4/`
  now trains `plain` + `penalty-1/2/4/8` instead of `plain` + `morphbpe`, and
  `v4prop` gained a required `crossing_penalty` argument
  (`v4prop <size> <1|2|4|8> [text]`), matching `v3prop`'s exact shape.
- 2026-08-21 - Confirmed the weighted rebuild reproduces v3's own pattern:
  aggregate boundary F1 against the resegmentation-audit silver set improves
  monotonically with penalty (16,384: plain 0.1694 -> penalty-1 0.4621 ->
  penalty-2 0.5246 -> penalty-4 0.6092 -> penalty-8 0.7372), while fertility
  also rises (2.13 at penalty-1 to 2.20 at penalty-8). `Dumalan ka keni.`
  correctly emits `D + um + alan` at every penalty. `Sumulat ako ng tula`
  emits `S + um + ulat` at penalties 1/2/4 but degrades to `Su + mu + lat`
  (no longer morphological) at penalty 8 -- a concrete, word-level
  illustration of why the aggregate monotonic silver improvement must not be
  read as "higher penalty is always better per word," exactly as
  `weighted_morphbpe_v3`'s own decisions already warn. `misamban` improves
  partially (`mi + sam + ban` at penalty 8, no longer forming `mis`, but
  still not the full `mi + samba + n` target) at 6,080/8,192/16,384; no
  penalty/size combination reaches the exact target boundary for this word
  at standard runtime. No penalty or vocabulary size is selected.
- 2026-08-21 - v4 reuses the v2 lexicon unchanged and adds zero new roots.
  Every example rule in EVIDENCE.md, the tests, and the audit only uses roots
  already present in `source_adjudicated_v2`'s lexicon (`aral`, `basa`,
  `datang`, `din`, `kan`, `sali`, `samba`) or a synthetic in-memory lexicon
  for rules whose only source example uses an unattested-in-corpus root
  (`lawe`, `pandilu`, `albe`), following `tests/test_morphology.py`'s own
  synthetic-lexicon convention.
- 2026-08-21 - Verification of cited pages relied on the PDF embedded text
  layer (`selected_method: "embedded_text"` in the OCR source manifest) plus
  cross-source triangulation (2+ independent books, or an independent
  dictionary headword), not visual page-image rendering, because this
  environment has no PDF rasterizer (`pdftoppm`/`poppler`, `fitz`, `pypdf`
  are all unavailable). All cited Forman/Mirikitani pages used embedded text,
  not OCR image inference.
- 2026-08-21 - Reject `paki-...-an` as a circumfix after checking its only
  two `-an`-suffixed near-matches: `pakitanan` is actually `pa- + kit(a) +
  -anan` (Mirikitani p.635, listed under a different heading), and
  `pakidinan` is `paki-` + the irregular suppletive stem `dinan` ("give to").
  Reject Tagalog `pinaka-` and suffix `-in` (no Kapampangan evidence found).
  Defer `mekipag-` and `peN-`/`piN-` (evidenced components but inconsistent
  or absent direct attestation of the combined form). Leave the `-ng` linker
  entirely out of scope per the user's explicit instruction to model it only
  as a linker with exact-host/context safeguards, not as an ordinary suffix.
- 2026-08-21 - Operationalize the documented `maN-`/`paN-` nasal place
  assimilation (dental/alveolar `t,d,n,s` -> `n`; labial `p,b,m` -> `m`;
  velar `k,g,q` -> `ng`; plus the irregular dental-to-`y` subclass
  `many-`/`meny-`) as a hypothesize-and-validate mechanism: try every
  phonologically plausible restoration of the deleted root-initial
  consonant, keep only the ones that reconstruct an exact attested root.
  This mirrors the existing `INFIX_IN`/`INFIX_UM` root-reconstruction
  pattern already used by the Table 1 baseline, so it stays a productive
  rule rather than a word list, and it is inherently safe because it can
  only ever fire when a real root is reconstructed.
- 2026-08-21 - Make the `paN-` nominalizer (and only that family, plus
  reduplication) recursive/compositional, since Mirikitani p.686 explicitly
  shows it stacking over `mag-`/`ma-`-prefixed stems (`pamagaral` = `pam-` +
  `(mag- + aral)`). Every other rule keeps one-level exact-root validation,
  matching the Table 1 baseline's conservatism.
- 2026-08-21 - Guard every new hypothesis-generating mechanism (vowel-hiatus
  suffix collapse, `w`-insertion, nasal-substitution root reconstruction,
  reduplication bases) with a minimum reconstructed-root length of 3,
  matching `source_adjudicated_v2`'s own stated policy of holding "roots
  shorter than three letters" as accident-prone. Discovered via a full-corpus
  resegmentation run: without this guard, 2,733 occurrences of the place-name
  fragment "San" were wrongly split into "Sa" + "n" using a 2-letter noise
  root already present in the reused v2 lexicon. Leave the original literal
  `-an` match unguarded, matching the paper-mandated Table 1 rule exactly.
- 2026-08-21 - Fixed a case-sensitivity bug found by the same full-corpus
  run: the new suffix/circumfix/reduplication matchers compared the raw
  mixed-case token against lowercase literal suffix/affix strings (e.g.
  `"ARAPAN".endswith("an")` is `False`), silently failing on ALL-CAPS and
  Title-Case corpus words. Fixed by discovering hypotheses against the
  lowercase comparison key and re-slicing the original-case string for
  output, exactly like the Table 1 baseline already does for its own
  prefix/suffix/clitic matching.
- 2026-08-21 - A full-corpus regression scan comparing v4 boundaries against
  v2 boundaries found 211 words where v2's single boundary was not preserved.
  Inspection showed these are expected consequences of the wider v4 rule set,
  not bugs: most became `ambiguous` because a second rule family now
  genuinely competes for the same word (correctly preserved rather than
  guessed), and a few (e.g. `Baya`, `Mako`) were stale v1-inherited boundaries
  in v2's own incrementally-updated stream that a full fresh resegmentation
  against the *same, unmodified* v2 lexicon now correctly resolves to
  `protected_root`.

- 2026-08-21 - Replace word-specific v3 constraints with the general integer
  score `allowed_frequency - penalty * crossing_frequency`. Crossing evidence
  changes global merge rank, but training still never applies a merge across a
  protected boundary and exported inference remains standard lexicon-free BPE.
- 2026-08-21 - Freeze penalties 1/2/4/8 and vocabularies
  6,080/8,192/16,384 before inspecting v3 outcomes. Keep every candidate
  unselected because the 1,197-form audit is training-derived silver evidence.
- 2026-08-21 - Preserve v2 unchanged as the paper-aligned and earlier
  boundary-safe baselines. Label v3 as a weighted MorphBPE extension/ablation;
  all v3 policies, metadata, commands, and reports declare no surface-specific
  training override or runtime guarantee.

- 2026-08-21 - Freeze source-adjudicated v2 as an exact-word allowlist rather
  than enabling every segmentation made possible by newly recorded roots. An
  affix analysis is accepted only when Forman explicitly cross-references the
  reconstructed root, Forman lists the derived form in that root entry, or ACD
  supplies the identical explicit hyphenated segmentation. Hold clitics,
  conflicts, short-root accidents, noisy rows, and root-only affix guesses.
- 2026-08-21 - The frozen v2 pass records 1,830 provisional root keys and 1,197
  externally relationship-supported derived forms (18,105 occurrences). Of
  those, 889 forms/8,713 occurrences add boundaries beyond source-adjudicated
  v1; 308 confirm existing boundaries. `sinulat` and `kabukasan` are mandatory
  boundary-safe runtime audits.
- 2026-08-21 - Keep all three 6,080/8,192/16,384 models as unselected
  candidates. Train matched Plain BPE, paper-runtime MorphBPE, and the
  boundary-safe extension with lexicon-free standard BPE inference, and keep
  every output under `experiments/source_adjudicated_v2/`.
- 2026-08-21 - Do not simultaneously hard-constrain all 1,197 externally
  relationship-supported derivations. That attempt preserved boundaries but
  caused severe character fragmentation because one context-free BPE merge can
  be internal to one analysis and cross a boundary in another. Guarantee exact
  standard-runtime pieces only for lowercase/title-case `sinulat` and
  `kabukasan`; retain the complete list as a measured silver evaluation set.
- 2026-08-21 - Add `v2prop` for the source-enriched MorphBPE candidate with
  paper-aligned standard runtime and `v2prop2` for the boundary-safe extension.
  Keep original `prop` as the paper-replication baseline.

- 2026-08-21 - Audit all 143,529 preserved word types, not only `sin...`
  forms. Generate 219,995 direct-root and frozen-rule hypotheses and retain
  unmatched words as unresolved rather than inferring that they are
  non-Kapampangan.
- 2026-08-21 - Treat exact Forman full-word root/stem entries and Bergaño
  entries explicitly labelled `Root` as root evidence. Treat Forman
  cross-references/unaffixable word classes and all Samson, ACD, UCLA, and
  Kaikki matches as lexical corroboration only. Edge-`q` relaxed matches are
  variant evidence and cannot nominate a new root automatically.
- 2026-08-21 - Label an affix analysis only as an exact-root-matched
  hypothesis. Root attestation does not prove the proposed affix relationship;
  every new hypothesis and conflict still requires adjudication before lexicon
  rebuilding or retraining.
- 2026-08-21 - Keep the full reconciliation isolated under
  `experiments/internet_root_reconciliation_v1/`. Do not mutate either
  operational lexicon or any tokenizer artifact, and do not retrain during the
  evidence-reporting pass.

- 2026-08-21 - Keep every comparison function's structured result unchanged
  and change only the three shorthand renderers. `prop`, `comp`, and `prop2`
  now show compact token counts, word-grouped pieces, and fertility; the
  explicit `kapampangan-morphbpe compare-tokenizers` command retains full JSON
  for IDs, offsets, fingerprints, and programmatic diagnostics.
- 2026-08-21 - Define displayed fertility as word-subword token count divided
  by the number of Unicode pretokenizer word pretokens. In sentence output,
  `|` separates input words and `+` separates subword pieces within a word;
  whitespace and punctuation remain represented by the input line rather than
  cluttering the piece rows.

- 2026-08-21 - Export all 4,914 deterministic accepted segmenter analyses as a
  rule-derived provisional/silver measurement list, but hard-audit only the
  five types/77 occurrences whose boundaries changed from the canonical
  segmenter. Treating all 2,634 automatic multi-morpheme analyses as simultaneous
  hard constraints blocked common internal character pairs and degraded toward
  character tokenization, demonstrating that the full automatic list is not a
  mutually consistent adjudicated gold set.
- 2026-08-21 - Implement rank-aware merge deferral rather than a permanent pair
  blacklist. A candidate is skipped only while its application at the proposed
  rank crosses a frozen audit boundary; it can become legal after earlier safe
  merges change the standard-runtime symbolization.
- 2026-08-21 - Preserve the exact source-adjudicated training surfaces, kinds,
  frequencies, character inventory, and vocabulary targets. Do not add synthetic
  morpheme seed sequences. This isolates the stronger merge-selection policy and
  avoids an unmatched training-corpus change relative to the existing controls.
- 2026-08-21 - Label `prop2` as a boundary-safe training extension with standard
  runtime, not as an unmodified MorphBPE paper replication. Its hard guarantee
  is closed-set and applies only to the five frozen source-adjudicated boundary
  changes; no lexicon or segmentation list is loaded at runtime.

- 2026-08-21 - Correct the primary inference contract after rechecking the
  thesis traceability and MorphBPE paper: morphology constrains merge selection
  during training, while the exported tokenizer uses ordinary BPE inference
  without lexicon metadata. Add `prop` for this primary comparison and retain
  `comp` only as a separately labelled runtime-constrained extension.

- 2026-08-21 - Add a separate `compare` project script rather than weakening
  the explicit `compare-tokenizers` interface. The shorthand accepts positional
  size, condition, and optional quoted text, then resolves only the six frozen
  local pairings and delegates to the same morphology-aware comparison path.
- 2026-08-21 - Default omitted text to `kabukasan`; accept an arbitrary quoted
  word or sentence as the third positional argument. Discover the repository
  from the current directory/parents or editable source checkout, with an
  explicit `--root` escape hatch.
- 2026-08-21 - PowerShell's read-only, all-scope `compare -> Compare-Object`
  alias takes precedence over executables. Document `compare.exe` as the safe
  Windows spelling; the bare spelling works only after
  `Remove-Item Alias:compare -Force` in the current session.
- 2026-08-21 - Replace the standalone `compare` project script with `comp` at
  the user's request. Windows also ships an unrelated `comp.exe`, but an
  activated virtual environment prepends this project's Scripts directory and
  therefore resolves the project command first without removing an alias.

- 2026-08-21 - Reuse the already hash-verified, target-independent plain stream
  (`c8aeadd8...`) only after re-proving exact surface/kind/frequency equality
  with both MorphBPE streams and confirming that it contains no protected
  boundaries. One Plain-BPE artifact per target is therefore a valid shared
  control for both MorphBPE conditions.

- 2026-08-21 - Interpret "original and experimental" as the canonical MorphBPE
  condition and the isolated source-adjudicated MorphBPE condition. Train each
  as one family to 16,384 with an 8,192 snapshot, preserving every existing
  6,080 artifact and leaving matched plain-BPE 8K/16K training outside scope.
- 2026-08-21 - Store the vocabulary ablation under
  `experiments/vocab_ablation_v1/`. Treat both requested sizes as unselected
  candidates because raw validation data remains unavailable.

- 2026-08-21 - Force OCR on all 424 Richards dissertation pages because the
  embedded layer contains only a repeated ProQuest notice. Treat its phonetic
  symbols and Kapampangan examples as discovery text requiring visual checks.
- 2026-08-21 - Strengthen the targeted historical `bucas` to modern `bukas`
  relationship using Bergaño plus the modern orthography's native `K`
  evidence, but do not create a global `C`-to-`K` rewrite.
- 2026-08-21 - Retain Richards' analysis of standalone `na` as contextual
  clitic evidence. Do not change the paper-defined per-pretoken stage order or
  treat `na + ya -> ne` as operational decomposition without method review.
- 2026-08-21 - Keep `pangulu` (north), `pangulo` (disputed in the example),
  `pamuntuk` (head/leader), and `presidente` distinct; spelling similarity is
  not evidence for normalization or internal segmentation.
- 2026-08-21 - Reuse usable embedded text and apply Windows `en-US` OCR only
  to pages with fewer than 20 non-whitespace characters. Blanket re-OCR
  degraded accents and column reading order on representative pages.
- 2026-08-21 - Do not install Unlimited-OCR for this pass. Its approximately
  3B BF16 weights do not safely fit the available 6 GB GPU once runtime
  overhead is included, while only 23 pages needed fallback OCR.
- 2026-08-21 - Treat `bukas` as a high-confidence provisional root candidate
  and retain historical `bucas` only as orthographic evidence pending review.
  Keep existing `datang` as a root. Leave `pangulo` nonoperational because the
  exact sentence conflicts with sources using `presidente`/`presidenti` or
  placing `pangulo` in the Filipino column.
- 2026-08-21 - Do not mutate the canonical lexicon or tokenizer artifacts from
  OCR evidence. An accepted addition requires a deterministic lexicon rebuild,
  parity validation, retraining, candidate selection, and artifact regeneration.
- 2026-08-21 - For the isolated local experiment, accept `bukas` as a
  provisional root, `bucas` only as an exact historical variant of `bukas`,
  `presidente` as a provisional documented root, and `pangulo` as an exact
  provisional borrowed/attested root under the user's adjudication authority.
  Do not infer `pang + ulo`, conflate `pangulo` with `pangulu`, or rewrite text.
- 2026-08-21 - The canonical dataset split files could not be recovered from
  the workspace, adjacent thesis directories, Downloads, or shell history.
  Use the preserved stream only after validating its recorded base lexicon,
  dataset, train-file, manifest, and stream hashes; resegment all word types,
  not only newly accepted exact forms.
- 2026-08-21 - Because validation text is unavailable, preserve the previously
  frozen 6,080 selection instead of manufacturing a new validation report.
  Retrain every frozen candidate and explicitly mark selection as inherited,
  not newly validation-selected.
- 2026-08-21 - Define the local plain-BPE control by clearing every protected
  boundary from the source-adjudicated prepared stream while retaining exact
  surfaces, kinds, frequencies, character inventory, special IDs, trainer,
  tie-breaking, and 6,080 target. This isolates morphology constraints as the
  tokenizer-training variable.
- 2026-08-21 - Morphology-constrained training cannot hard-guarantee every
  inference boundary because a merge learned in an unprotected occurrence can
  apply elsewhere. Keep `compare-tokenizers`/`comp` as an optional
  runtime-constrained diagnostic that loads the lexicon and restarts BPE inside
  each segment. The paper-aligned primary runtime remains artifact-only
  standard BPE and is compared through `prop`.
- 2026-08-21 - Reuse one plain-BPE control for the original and adjudicated
  comparisons only after an exact gate proved that clearing boundaries from
  both prepared streams produces identical surface/kind/frequency counts. The
  artifact metadata records both MorphBPE fingerprints.
- 2026-08-21 - Keep the existing response for zero or one pretoken. For raw
  multi-pretoken text, return normalized text, a sentence display, and lossless
  pretokens; analyze only word pretokens and set other analyses to `null`.
- 2026-08-16 - NFC only; no unreviewed spelling rewrite. Evidence rows are
  retained but nonoperational.
- 2026-08-16 - Use paper-only affixes and conservative exact reference roots;
  ambiguous same-stage analyses remain unchanged.
- 2026-08-16 - Use PyO3/maturin Rust preprocessing with Python as the readable
  reference and full train/validation word-type parity as a gate.
- 2026-08-16 - Character BPE counts no pair at a protected offset; ties use
  descending count then UTF-8 lexical pair order.
- 2026-08-16 - Freeze sizes from `4/8/16 * sqrt(train word types)`, rounded to
  64 and bounded by the 1,592-entry initial inventory: 1,656/3,008/6,080.
- 2026-08-16 - Select lexicographically by the pre-frozen hierarchy; 6,080 won
  on lowest validation proxy morphological distance.
- 2026-08-16 - Keep `tgl` explicitly Tagalog-labeled; do not claim it satisfies
  the paper's Filipino parallel-data condition.

## Specifications and invariants

- `stochprop` shorthand syntax is
  `stochprop <6k|8k|16k> <0.1|0.2> ["text or sentence"]` (same shape as
  `v3prop`/`v4prop`/`nllbprop`); omitted text defaults to `misamban`. Prints
  three conditions per call at the fixed `crossing_penalty=4`: Plain BPE,
  MorphBPE p4, and the stochastic-dropout condition
  (`stochastic-p4-d<rate>`), all real `RuntimeTokenizer`-protocol artifacts
  (no adapter needed, unlike `nllbprop`). `lexicon_used_at_runtime`/
  `morphology_boundaries_enforced_at_runtime` are both `false`, matching
  every other prop command. Cached corpus-wide boundary-F1/MCF1 block reads
  `reports/runtime-evaluation.json` (plain/penalty-4) and
  `reports/stochastic-morphbpe-runtime-evaluation.json` (the stochastic
  condition); degrades silently if either is missing.
- `nllbprop` shorthand syntax is
  `nllbprop <6k|8k|16k> <1|2|4|8> ["text or sentence"]` (same shape as
  `v3prop`/`v4prop`); omitted text defaults to `misamban`. Prints four
  conditions per call: NLLB-200 (native, pretrained, encode-time only,
  never retrained on this corpus), the Unigram ablation (fresh Unigram-LM
  tokenizer trained on this project's own corpus at the matched local
  vocabulary size -- explicitly labeled `unigram_ablation_is_nllb_tokenizer:
  false`, NOT NLLB's actual tokenizer), Plain BPE, and MorphBPE at the given
  crossing penalty. `lexicon_used_at_runtime`/
  `morphology_boundaries_enforced_at_runtime` are both `false`, matching
  every other prop command's contract. Requires the optional
  `nllb-baseline` extra, the fetched NLLB tokenizer files, and the trained
  Unigram ablation at the requested size; raises a clear `ImportError`/
  `FileNotFoundError` (not a bare traceback) if any are missing, without
  affecting any other installed command.
- `v4prop` shorthand syntax is
  `v4prop <6k|8k|16k> <1|2|4|8> ["text or sentence"]` (matches `v3prop`'s
  shape exactly, since v4 is now also a weighted-penalty condition); omitted
  text defaults to `misamban`. Output declares
  `comparison_mode: expanded_morphology_v4_weighted_standard_runtime`,
  `lexicon_used_at_runtime: false`, and
  `morphology_boundaries_enforced_at_runtime: false`, matching the paper-
  aligned/prop2/v2prop/v3prop contract: standard runtime is ordinary
  lexicon-free BPE; morphology only constrains merge learning at training time.
  After the printed comparison, `v4prop` also prints a cached
  Morphological-Consistency-F1 (MCF1) block for plain vs. the selected
  penalty at that size, read from `reports/runtime-evaluation.json`
  (`cli._v4_morphological_consistency`); it is silently omitted if that
  report has not been generated yet by `validate`.
- v4 artifact paths are
  `experiments/expanded_morphology_v4/artifacts/plain/candidates/vocab-<size>`
  and
  `experiments/expanded_morphology_v4/artifacts/penalty-<1|2|4|8>/candidates/vocab-<size>`.
  There is no standalone unweighted `morphbpe` condition; it was replaced by
  the penalty grid (see Decisions).
- v4's `ExpandedSegmentation` (in
  `experiments/expanded_morphology_v4/expanded_morphology.py`, independent of
  `src/kapampangan_morphbpe/models.py`) carries both `segments` (lossless
  surface pieces, feeding `PreparedSequence.protected_boundaries` exactly like
  the baseline) and `underlying_units` (a parallel list of `MorphUnit(surface,
  underlying, kind)` naming the true morpheme even where morphophonology
  altered the surface). `misamban` -> `segments=("mi","samba","n")`,
  `underlying_display="mi- + samba + -an"`.
- v4's rule-family recursion is bounded to depth 4 with per-(depth, token)
  memoization; only the `paN-` nominalizer and reduplication call
  `_valid_host_analysis(..., allow_recursive=True)`. Every other rule family
  validates its remainder as an exact lexicon root/compound only, one level.
- v4's `prepare()` stage asserts `sorted((surface, kind, frequency) for ...)`
  is identical between the v2 stream and the newly resegmented v4 stream
  (only `protected_boundaries` may differ) before writing any output.

- Compact comparison layout is:
  `<normalized input>`, followed by aligned `MorphBPE` and `Plain BPE` rows
  containing word-token count and grouped pieces, followed by fertility to two
  decimal places. It must work identically for `prop`, `comp`, and `prop2`.
- Only shorthand presentation changes. Token sequences, counts, offsets, IDs,
  artifact loading, runtime constraints, and comparison modes remain unchanged.

- Boundary-safe shorthand syntax is
  `prop2 <6k|8k|16k> ["text or sentence"]`; omitted text defaults to
  `kabukasan`. It has no original/experimental condition argument because it
  refers only to the isolated boundary-safe source-adjudicated extension.
- `prop2` reports
  `comparison_mode: boundary_safe_training_standard_bpe_runtime`,
  `lexicon_used_at_runtime: false`,
  `morphology_boundaries_enforced_at_runtime: false`, and
  `paper_replication_training: false`.
- Frozen full silver list: 4,914 accepted types/536,972 occurrences, comprising
  2,634 accepted decompositions, 2,256 protected roots, and 24 protected
  compounds. Its SHA-256 is
  `a5b99ffd4eabac803f156024deb4bbdbe2d58ade57b4d52909b4cfffaaff80e0`.
- Frozen hard-audit list: `Bucasan`, `Kabukasan`, `kabukas`, `kabukasan`, and
  `pabukas`; 5 types/77 occurrences; SHA-256
  `0badaef6ed5d6a2747efdf81049804d33c6497d0a04a272361252a0586b2be2d`.
- Boundary-safe artifacts are under
  `experiments/boundary_safe_v1/artifacts/candidates/vocab-<size>`.
  Fingerprints: 6,080
  `b531b199f71d04d867b1143830fc8e4da921897647865a21b4218eeb5247ff5f`;
  8,192
  `51251b5e637459561d1d3f731ab9effe3303589852734b6030cd13ef9c344fc2`;
  16,384
  `b7a2768e0a6b2f20f6bde9316264dc66b6d0ad2d0b25c8b6134b0a616167c29c`.

- Paper-aligned shorthand syntax is
  `prop <6k|8k|16k> <original|experimental> ["text or sentence"]`.
  Output declares `comparison_mode: paper_aligned_standard_bpe_runtime`,
  `lexicon_used_at_runtime: false`, and
  `morphology_boundaries_enforced_at_runtime: false`.
- `comp` output declares
  `comparison_mode: runtime_constrained_morphology_extension`,
  `paper_aligned_standard_runtime: false`, and
  `lexicon_used_at_runtime: true`. Do not use it as the primary thesis or NLLB
  tokenizer condition.

- Shorthand syntax is
  `comp <6k|8k|16k> <original|experimental> ["text or sentence"]`.
  It rejects other sizes/conditions through argparse and retains equal-size
  Plain-BPE/MorphBPE validation in `_compare_tokenizers`.
- `compare` maps 6K to the exact 6,080 selected artifacts, 8K to 8,192
  candidates, and 16K to 16,384 candidates. `experimental` maps to the
  source-adjudicated artifact and lexicon; `original` maps to canonical inputs.

- Shared Plain-BPE ablation artifacts are at
  `experiments/vocab_ablation_v1/artifacts/plain/candidates/vocab-8192` and
  `vocab-16384`; their artifact type is `kapampangan_plain_bpe`.
- Plain-BPE fingerprints: 8,192
  `115de1e49ae6530370c57a53bd89e6c054d6353eb8adc400ea028c7f499a5e0e`;
  16,384
  `b690d8ae4faffb9f11c5c0ef0e5e7a8946dfa109e57d3d2a9bfdc2b0ae81d914`.

- Vocabulary-ablation artifact paths are
  `experiments/vocab_ablation_v1/artifacts/<condition>/candidates/vocab-8192`
  and `vocab-16384`, where condition is `original` or `source-adjudicated`.
- Original fingerprints: 8,192
  `06662a9067835cddcb4c7a9a13eebd9702def7a4a39b02bb48dc080efff89aff`;
  16,384
  `529d1b81c6c4806e1ad8b2744e228e7a91b0e34becd0fee75d4ef9e980ec3606`.
- Source-adjudicated fingerprints: 8,192
  `5eec98b74730717e76b0603552269b83545af8741c9b1aed1604389da317d1ef`;
  16,384
  `ed616c40a883fd395c2793804c2a81de054764e91813380dac8070efe9293ee7`.

- `segment --text` accepts a raw word or sentence. Sentence displays preserve
  nonword surfaces and insert ` || ` only at accepted morphological boundaries.
- Stage order: pre-tokenize -> morphology -> constrained Morph-BPE.
- Morphology order: normalize, empty, compound, root, circumfix, prefix,
  infix, suffix, clitic, unchanged.
- Runtime reads only the artifact, performs NFC/pretokenization/learned merges,
  preserves normalized code-point offsets, and uses `<unk>` ID 1 for unseen
  Unicode.
- Special IDs: `<pad>` 0, `<unk>` 1, `<s>` 2, `</s>` 3.
- Final artifact: vocabulary 6,080, merges 4,488, fingerprint
  `d3974f566756314f961a678a6bbf665a4ed3ecd2e64a82826c01950aa3e0e14e`.
- Candidate/final artifacts include dataset fingerprints and deterministic
  checksums; final repeated builds must be byte-identical.
- Isolated experiment root: `experiments/source_adjudicated_v1/`; generated
  resources, streams, reports, configs, and artifacts stay below that directory
  and are git-ignored.
- Local experiment artifact: vocabulary 6,080, merges 4,488, fingerprint
  `4adca48dfa9e92ba665569f72fdc9ff289d603432f42833708f7cefc071b67f9`.
- Morphology and BPE outputs are distinct contracts. An atomic protected root
  has no internal boundary, so runtime BPE may still split it into statistical
  subwords; that split is not an adjudicated morpheme analysis.
- `compare-tokenizers` requires a `kapampangan_plain_bpe` artifact, a
  `kapampangan_morphbpe` artifact, the MorphBPE lexicon, equal vocabulary sizes,
  and raw text. It reports pieces, IDs, offsets, counts, morphology analyses,
  and whether the piece sequences differ.
- Paper-aligned MorphBPE inference uses the artifact-only standard BPE runtime;
  morphology constrains merge learning but is not loaded at inference. The
  optional runtime-constrained diagnostic applies morphology first and restarts
  BPE inside each segment, providing a stronger hard-boundary extension.

## Validation

- `stochprop` CLI - `ruff format --check`, `ruff check`, and
  `mypy --strict` passed for `cli.py` and `tests/test_cli.py`. 10 new
  tests pass (`test_stochastic_paths` parametrized over all sizes/dropout
  rates, `test_stochprop_labels_every_condition`,
  `test_stochastic_cached_metrics_returns_none_when_report_missing`,
  `test_stochastic_cached_metrics_reads_cached_reports`,
  `test_stochprop_prints_cached_metrics_when_report_present`). Full suite:
  135 passed (125 prior + 10 new). Editable reinstall created
  `.venv/Scripts/stochprop.exe`. Real commands exercised end-to-end:
  `stochprop 8k 0.2 "Sumulat ako ng tula."` (correctly shows Plain BPE
  fertility 1.25, MorphBPE p4 and Stochastic d0.2 both 1.50, but with
  different pieces -- `S + um + ulat` vs. `Su + mu + lat` -- and the cached
  diagnostic block underneath showing Stochastic d0.2 ahead on both
  corpus-wide metrics despite losing on this specific word),
  `stochprop 6k 0.1 "misamban"`, and `--help` output, all passed.
- Stochastic MorphBPE (`train_stochastic_morphbpe.py`) - `ruff format
  --check`, `ruff check`, and `mypy --strict` passed for
  `stochastic_bpe.py`, `train_stochastic_morphbpe.py`, and
  `test_stochastic_bpe.py`. 8 new focused unit tests pass
  (`test_zero_dropout_matches_weighted_morphbpe`,
  `test_repeated_training_with_dropout_is_byte_identical`,
  `test_different_seeds_can_produce_different_dropout_counts`,
  `test_duplicate_merge_from_leftover_dropout_occurrences_is_not_double_logged`,
  `test_protected_boundary_never_crossed_regardless_of_dropout_rate`,
  `test_same_pair_allowed_at_one_position_and_protected_at_another_in_one_word`
  -- the real-corpus-bug regression test,
  `test_stochastic_training_rejects_invalid_inputs`,
  `test_pathological_dropout_rate_raises_instead_of_looping_forever`). Full
  suite: 125 passed (117 prior + 8 new). Real training run on the full
  corpus: both dropout rates reached exactly 6,080/8,192/16,384 at every
  size, zero protected-boundary merge violations, two independent
  in-memory builds byte-identical, real determinism-rebuild artifact
  comparison byte-identical, and a before/after hash check confirmed no
  existing v4 artifact was altered.
- Stochastic MorphBPE result (silver, against this experiment's own
  resegmentation audit/morphology index -- same gold source as every other
  v4 metric here, not independent gold) - both dropout rates beat plain
  penalty-4 on boundary F1 and MCF1 at every vocabulary size, monotonically
  increasing with dropout rate: at 8,192, boundary F1 0.5867 (penalty-4) ->
  0.6076 (+3.6%, dropout 0.1) -> 0.6395 (+9.0%, dropout 0.2); MCF1 0.2168
  -> 0.2302 (+6.2%) -> 0.2308 (+6.5%). Same monotonic pattern at 6,080 and
  16,384 (full table in README.md/Decisions above). Fertility rose modestly
  alongside (2.34 -> 2.44 at 8,192 dropout 0.1), the same tradeoff already
  established for the plain penalty grid. Word-level check: `misamban`
  improves at dropout 0.2 (`mi + sam + ban`, matching the partial
  improvement previously only seen at plain penalty-8) and
  `kabukasan`/`Dumalan` stay stable, but `Sumulat` regresses from the
  correct `S + um + ulat` (plain penalty-4) to `Su + mu + lat` (losing the
  `-um-` infix) at both dropout rates -- the same kind of word-specific
  regression already documented for the plain grid at penalty-8. No
  configuration is selected.
- `evaluate_unigram_ablation.py` - read-only against the existing
  resegmentation audit (5,897 rows)/morphology index (13,615 rows)/
  `runtime-evaluation.json`; wrote a new, separate report without modifying
  any of them. Round-trip assertion (`"".join(pieces) == surface`) held for
  every audit row at all three vocabulary sizes, confirming the raw
  `tokenizers.Tokenizer` encode path (no decoder configured) reconstructs
  text correctly by plain concatenation. `ruff format --check`, `ruff
  check`, and `mypy --strict` passed (required importing `SCHEMA_VERSION`/
  `DATASET_FINGERPRINT` directly from `kapampangan_morphbpe.constants`
  rather than via `run_experiment.SCHEMA_VERSION`, since mypy strict's
  implicit-reexport rule blocks reading a name through a module that itself
  only imported it from elsewhere). See Decisions above for the actual
  boundary-F1/MCF1 numbers and their interpretation.
- `nllbprop` cached-metrics extension - 3 new tests
  (`test_nllb_cached_metrics_returns_none_when_report_missing`,
  `test_nllb_cached_metrics_reads_cached_report`,
  `test_nllbprop_prints_cached_metrics_when_report_present`) pass, mirroring
  the existing `v4prop` cached-metrics test trio exactly. Full suite: 117
  passed (114 prior + 3 new). Real command re-verified end-to-end:
  `nllbprop 8k 4 "Makisamba tamu king pisamban abak."` (the user's own
  example) now prints the corpus-wide diagnostic block showing MorphBPE
  p4's boundary F1 (0.5867) well above the Unigram ablation's (0.4363),
  correctly contextualizing why that one sentence looked the other way.
- `nllbprop` CLI - all three vocabulary sizes trained for the Unigram
  ablation reached their exact targets (6,080/8,192/16,384) with the
  before/after preservation gate passing (no existing v4 plain/penalty
  artifact touched). `ruff format --check`, `ruff check`, and
  `mypy --strict` passed for `cli.py` and `tests/test_cli.py`. Full suite:
  114 passed (110 prior + 4 new: `test_nllb_paths` parametrized over all
  three sizes, and `test_nllbprop_labels_every_condition_and_flags_the_ablation`
  verifying argument passthrough and that all four condition labels plus the
  "NOT NLLB's tokenizer" disclaimer appear in the printed output). Editable
  reinstall created `.venv/Scripts/nllbprop.exe`. Real commands exercised
  end-to-end: `nllbprop 8k 4 "Sumulat ako ng tula."` (NLLB/Plain BPE both
  emit `Sum(ul)/▁Sum + ulat`-style 5-piece splits at fertility 1.25; Unigram
  ablation and MorphBPE p4 both reach fertility 1.50, though via different
  pieces -- `Sumul + at` vs. `S + um + ulat`), `nllbprop 6k 1 "misamban"`,
  `nllbprop 16k 8 "Dumalan ka keni."`, and `--help` output, all passed.
- Unigram ablation - trained in ~14 seconds on the full 143,665-type/
  3,182,053-occurrence v4 plain stream, reaching exactly the target
  vocabulary size (8,192) with all four special tokens
  (`<pad>`/`<unk>`/`<s>`/`</s>`) landing at IDs 0/1/2/3 as required. A
  before/after directory-hash check confirmed training it did not alter any
  existing v4 `plain`/`penalty-1/2/4/8` artifact. `ruff format --check`,
  `ruff check`, and `mypy --strict` passed for both new scripts (one
  targeted `# type: ignore[no-untyped-call]` needed for
  `trainers.UnigramTrainer`, which lacks type stubs in this version of the
  `tokenizers` package even though `Tokenizer`/`models.Unigram` are typed).
  The full existing suite (110 tests) still passed unchanged.
- Unigram ablation result (silver, encode-time only, illustrative -- not an
  independent evaluation) - average fertility over the same 23 test items:
  NLLB (native, 256,204 vocab) 2.1558, **Unigram ablation (matched 8,192
  vocab, this corpus) 2.5145**, Plain BPE (8,192) 2.5906, MorphBPE penalty-4
  (8,192) 2.7029. The Unigram ablation sits close to Plain BPE/MorphBPE and
  far above NLLB despite sharing NLLB's Unigram-LM algorithm family,
  supporting the conclusion that NLLB's vocabulary size and multilingual
  training -- not the Unigram-LM algorithm itself -- drive its lower
  fertility in the native-NLLB comparison. Illustrative rows: `misamban` ->
  Unigram ablation `mi + samban` (fertility 2.00, vs. NLLB `▁mis + amban`
  also 2.00) -- notably different pieces from either BPE condition
  (`mis + amban`) despite the same fertility number. `Sumulat ako ng tula`
  -> Unigram ablation `Sumul + at + a + ko + ng + tula` (fertility 1.50,
  matching local MorphBPE's 1.50 rather than NLLB's or Plain BPE's 1.25).
  Full 4-way, 23-item table in
  `experiments/expanded_morphology_v4/reports/nllb-baseline-comparison.md`.
- NLLB-200 baseline comparison - download integrity confirmed: all four
  fetched file sizes matched `HfApi.model_info(files_metadata=True)` exactly
  (tokenizer.json 17,331,176 bytes; sentencepiece.bpe.model 4,852,054 bytes;
  special_tokens_map.json 3,548 bytes; tokenizer_config.json 564 bytes), and
  network reachability to huggingface.co was confirmed before installing any
  package. `python -m ruff format --check`, `python -m ruff check`, and
  `python -m mypy --strict` all passed for the new
  `nllb_baseline_report.py`; the full existing suite (110 tests) still
  passed unchanged after adding it, since it touches no package code.
  `git diff --check` on the new/changed files found zero real whitespace
  issues (only the pre-existing, unrelated Windows CRLF autocrlf notices
  every prior validation pass in this file also reports).
- NLLB-200 baseline comparison results (silver, encode-time only, not
  independent evaluation) - averaged over the 23 test items (3 fixed
  sentences + a deterministic 20-word prefix of the resegmentation audit),
  NLLB fertility 2.1558 vs. local Plain BPE 2.5906 vs. local MorphBPE
  penalty-4 2.7029 (all at vocab 8,192 locally). NLLB's lower fertility is
  confounded with its ~30x larger vocabulary (256,204 vs. 8,192 entries) and
  must not be read as better morphological alignment; see README/report for
  the full disclaimer. Piece strings never matched byte-for-byte across
  NLLB and either local condition (0/23 both), which the report explicitly
  flags as an expected consequence of disjoint vocabularies (NLLB's `▁`
  Metaspace convention vs. this project's literal space pieces), not a
  segmentation-disagreement finding. Illustrative rows: `misamban` ->
  NLLB `▁mis + amban` (fertility 2.00), identical pieces to local Plain BPE
  and MorphBPE penalty-4 at this vocab/penalty (also `mis + amban`, 2.00) --
  none of the three conditions reach the `mi + samba + n` target boundary.
  `Sumulat ako ng tula` -> NLLB `▁Sum + ulat + ▁ako + ▁ng + ▁tula` (fertility
  1.25, same word-piece split as local Plain BPE); local MorphBPE penalty-4
  is the only condition producing the morphologically aligned
  `S + um + ulat` (fertility 1.50). Full 23-item table in
  `experiments/expanded_morphology_v4/reports/nllb-baseline-comparison.md`.
- MCF1 implementation - `prepare()` wrote `morphology-index.jsonl` with
  13,615 rows (hash-verified in the segmentation manifest); `validate()`
  computed MCF1 for all 5 conditions x 3 sizes in ~27s total. Full table
  (F1, precision, recall) at every size/penalty is recorded in
  `reports/runtime-evaluation.json`; monotonic improvement with penalty held
  at all three sizes (see Decisions for the numbers). 4 new focused tests
  (`tests/test_expanded_morphology_v4_metrics.py`) hand-verify the TP/FP/FN
  pair counts against a worked 5-word example (TP=3, FP=1, FN=2,
  precision=0.75, recall=0.6, F1=0.6667), an empty-input zero case, and the
  single-character exclusion filter; `_capped_pairs` determinism is checked
  separately. 3 new CLI tests confirm `v4prop` prints the cached MCF1 block
  when the report exists and stays silent (no failure) when it does not.
  Full Python suite - 110 passed (103 prior + 4 metric tests + 3 CLI tests).
  Ruff and strict mypy passed for the package and for
  `experiments/expanded_morphology_v4/*.py` explicitly.
- v4 vs. thesis proposal - Table 1, the paper's own "prevent...crossing"
  MorphBPE description, and the Fertility Rate/Boundary F1 formulas were all
  confirmed to match this repository's existing implementation by reading
  the actual proposal PDF (not assumed from prior session notes). The one
  new implementation this triggered (MCF1) is captured above; the scope
  question (reduplication) and the baseline-architecture gap (native
  NLLB-200 SentencePiece tokenizer vs. this repo's Plain-BPE control) are
  recorded as open items below, not resolved by this pass.

- v4 weighted rebuild training - `plain` plus `penalty-1/2/4/8` each reached
  exactly 6,080/8,192/16,384 (14,792 merges at 16,384 for every condition) in
  two byte-identical in-memory builds with zero protected-boundary merge
  violations. All 15 artifacts passed checksum/reload validation. All six
  preserved artifact groups remained hash-identical before and after.
  Supersedes the "v4 training"/"v4 silver diagnostics"/"v4 CLI" bullets below,
  which describe the earlier unweighted `morphbpe` condition this rebuild
  replaced (kept for history, not current).
- v4 weighted rebuild silver diagnostics (training-derived, not independent
  gold) - boundary F1 (penalty vs. plain) rose monotonically with penalty at
  every size, matching `weighted_morphbpe_v3`'s own pattern: at 16,384,
  0.1694 (plain) -> 0.4621 (p1) -> 0.5246 (p2) -> 0.6092 (p4) -> 0.7372 (p8);
  exact-segment types 913 -> 1,610 -> 2,002 -> 2,360 -> 2,888; fertility rose
  from 2.129 to 2.203. Same pattern at 6,080 and 8,192. `Dumalan ka keni.`
  emits `D + um + alan` at every penalty and size. `Sumulat ako ng tula`
  emits `S + um + ulat` at penalties 1/2/4 (all sizes) but degrades to
  `Su + mu + lat` at penalty 8 (8k) -- concrete evidence that the aggregate
  monotonic silver improvement is not a per-word guarantee. `misamban`
  improves from `mis + amban` (penalties 1/2/4, all sizes) to
  `mi + sam + ban` at penalty 8 (all sizes) -- no longer forming the
  boundary-crossing `mis` token, but still not the exact `mi + samba + n`
  target at any tested penalty/size. No configuration is selected.
- v4 weighted rebuild CLI - `v4prop` now requires a `crossing_penalty`
  argument (`v4prop <size> <1|2|4|8> [text]`), matching `v3prop`'s shape;
  editable reinstall refreshed `.venv/Scripts/v4prop.exe`. All four penalties
  at 8k passed for both `"Sumulat ako ng tula"` and `"Dumalan ka keni."` with
  matched vocabulary sizes and `lexicon_used_at_runtime: false`. 13 new CLI
  tests (`test_v4_comparison_paths`, `test_v4_command_has_no_surface_specific_guarantee`)
  pass alongside the existing 90.
- Full Python suite after the rebuild - 103 passed (90 prior + 13 new v4 CLI
  tests). Ruff format/lint and strict mypy passed for the full package and
  for `experiments/expanded_morphology_v4/*.py` explicitly.

- v4 resegmentation - all 143,529 preserved word types resegmented against the
  unmodified v2 lexicon in ~33s; exact surface/kind/frequency parity with the
  v2 stream held (only boundaries changed). Status types: 9,026 accepted,
  4,565 protected root, 24 protected compound, 890 ambiguous (preserved, not
  guessed), 129,024 unchanged. 5,897 types (42,393 occurrences) changed
  relative to v2. The required target `misamban` (a real corpus word, 8/16
  occurrences lower/title-case) resolved via `CIRCUMFIX_MI_AN` to surface
  `mi + samba + n`, underlying `mi- + samba + -an`, exactly as specified, both
  against the real v2 lexicon and a synthetic test fixture.
- (superseded, kept for history) v4 training - `plain` and `morphbpe` conditions each reached exactly
  6,080/8,192/16,384 (14,792 merges at 16,384 for both) in two byte-identical
  in-memory builds with zero protected-boundary merge violations; all six
  artifacts passed checksum/reload validation with distinct fingerprints
  (e.g. 8,192 plain `165dddec...`, morphbpe `fd29b43b...`). All six preserved
  artifact groups (canonical, v1, v2, boundary-safe-v1, weighted-v3,
  vocab-ablation-v1) were hash-identical before and after every prepare/
  train/validate run.
- (superseded, kept for history) v4 silver diagnostics (training-derived, not independent gold) - boundary
  F1 for morphbpe vs. plain was 0.3699/0.2454 at 6,080, 0.3749/0.2325 at
  8,192, and 0.3702/0.1694 at 16,384; exact-segment types were 913/666,
  1,076/745, and 1,328/913 respectively. `v4prop 8k "pekamaragul"` visibly
  demonstrates the training bias at standard runtime (`peka + maragul` under
  MorphBPE vs. one piece `pekamaragul` under Plain BPE); `misamban`/
  `kabukasan`/`sinulat` round-trip losslessly at every size but land on the
  same BPE pieces under both conditions (`mis + amban`, `ka + bukas + an`,
  `sin + ulat`), correctly demonstrating morphology-constrained training is a
  bias, not a runtime guarantee, exactly like every prior experiment's
  `sinulat`/`kabukasan` regression check.
- (superseded, kept for history; `v4prop` now requires a penalty argument) v4 CLI - editable reinstall created `.venv/Scripts/v4prop.exe`;
  `v4prop 6k`, `v4prop 8k "misamban"`, and
  `v4prop 16k "Misamban la ing tau."` all passed with matched vocabulary
  sizes and `lexicon_used_at_runtime: false`.
- Full Python suite - 90 passed (70 pre-existing + 20 new v4 tests, including
  the mandatory `misamban` case against both a synthetic lexicon and the real
  v2 lexicon, every new rule family, ambiguity preservation, the short-root
  safeguard regression, and mixed-case input). Ruff format/lint and strict
  mypy passed for the full `kapampangan_morphbpe` package (23 files) and for
  `experiments/expanded_morphology_v4/*.py` explicitly (mypy strict has no
  default coverage of `experiments/`, matching how prior experiment runners
  were checked).
- Two real defects were found and fixed via a full-corpus resegmentation
  dry run before finalizing artifacts: (1) `underlying_units` could
  desynchronize from `segments` when a nasal-substitution restoration
  consumed an entire leading segment (`Pampang` crashed
  `ExpandedSegmentation.__post_init__`); (2) suffix/circumfix/reduplication
  matching compared the raw mixed-case token against lowercase literal
  strings, silently failing on ALL-CAPS/Title-Case corpus words (`ARAPAN`,
  `Daratang`). Both are covered by regression tests and the corpus was fully
  reprepared/retrained/revalidated after each fix.

- Weighted v3 training - penalties 1/2/4/8 each reached exactly
  6,080/8,192/16,384 in two byte-identical builds with zero protected-training-
  boundary violations. Twelve candidate manifests passed checksum/reload,
  matched target sizes, declared lexicon-free runtime, and contained empty
  surface-specific override/guarantee lists. Existing artifacts were unchanged.
- Weighted v3 silver diagnostics - at 8,192, Plain/Paper/penalty-4 boundary F1
  was 0.121586/0.358481/0.666641; exact types were 56/83/232; missed-boundary
  types were 1,025/983/681; fertility was 1.501961/2.173819/2.485004. These are
  non-independent training-derived diagnostics, not a thesis effectiveness test.
- Weighted v3 runtime - `v3prop 8k 2 "Sumulat ako ng tula"` emitted
  `S + um + ulat` versus Plain `Sum + ulat`; penalty 4/8 also emitted
  `s + in + ulat` and `ka + bukas + an` without word-specific overrides.
  All 12 size/penalty command combinations round-tripped successfully.
- Quality gates - 70 Python tests passed. Ruff formatting/lint, strict mypy,
  Python compilation, Git whitespace checks, editable installation, deterministic
  reports, and preservation gates passed.

- Source-adjudicated v2 adjudication - 1,830 provisional root keys and 1,197
  explicitly relationship-supported derived types/18,105 occurrences; 889
  types/8,713 occurrences add boundaries beyond v1 and 308 confirm existing
  analyses. Evidence relations: 1,175 Forman root-entry listings, 28 Forman
  cross-references, and 99 ACD explicit hyphenated segmentations.
- V2 training - Plain BPE, source-enriched paper-runtime MorphBPE, and
  boundary-safe families reached exactly 6,080/8,192/16,384 entries in two
  byte-identical builds each. All protected-training-boundary violations were
  zero; all snapshotted pre-existing artifacts remained hash-identical.
- Matched Plain controls - v2 Plain BPE `vocab.json` and `merges.json` match the
  existing 6,080/8,192/16,384 controls exactly, proving identical statistical
  training input after boundaries are cleared.
- Required standard-runtime regressions - all three boundary-safe artifacts emit
  exact `s + in + ulat`, `S + in + ulat`, `ka + bukas + an`, and
  `Ka + bukas + an` without a runtime lexicon. The source-enriched paper-runtime
  artifacts still emit `sin + ulat`, correctly demonstrating that ordinary
  MorphBPE training is a bias rather than a hard inference constraint.
- Full external relation measurement (silver, not gold) - boundary-safe missed
  875/1,197 types at 6,080, 886 at 8,192, and 921 at 16,384; exact segment types
  were 116, 145, and 197 respectively. Do not generalize the four-form hard
  guarantee to the full list.
- CLI - editable install created `v2prop.exe` and `v2prop2.exe`; all six
  lowercase and all three title-case real comparisons passed, including quoted
  sentence input.
- Python suite - 53 passed. Ruff lint/format, strict mypy, Python compilation,
  artifact checksum/reload validation, deterministic rebuilds, and Git
  whitespace checks passed.

- Full-dataset internet-root reconciliation - 143,529/143,529 unique word rows
  and 219,995 candidate rows; every word has at least one candidate. Decisions:
  4,914 already analyzed, 5,838 single exact-root-matched hypotheses, 117
  exact-root conflicts, 20 current-rule conflicts, 10,406 lexically attested
  unresolved, 7,471 probable-noise unresolved, and 114,763 unresolved with no
  source match. The 5,838 single matches split into 2,335 direct-root additions
  and 3,503 proposed affix analyses.
- Source indexes - Forman 3,349 forms (2,710 eligible root/stem, 429
  cross-reference, 109 unaffixable, 101 unclassified), Bergaño 5,202, Samson
  6,874, ACD 826, UCLA 291, and Kaikki 1,650; 13,381 unique normalized alias
  keys across sources.
- Diagnostics - `sinulat` retained `s + in + ulat` from `INFIX_IN` with exact
  `sulat` root evidence. `kabukasan` retained `ka + bukas + an`; Forman's
  `kabukasan` entry was correctly classified as a cross-reference while
  `bukas` remained exact root/stem evidence.
- Integrity - output row coverage, output SHA-256 values, runner SHA-256, and
  manifest fingerprint passed; Richards IDs `ocr-010` through `ocr-012` were
  absent from source indexes/CSV evidence. Operational resources and artifacts
  were hash-identical before/after the audit.
- Reconciliation runner - end-to-end execution passed. Ruff format/lint,
  Python compilation, and scoped Git whitespace check passed.

- Real shorthand smoke tests - `prop 8k experimental`, `comp 8k experimental`,
  and `prop2 8k` displayed the compact four-line layout for `kabukasan`;
  `prop2` sentence output grouped five words and reported fertility 1.40.
- Explicit JSON regression - existing `kapampangan-morphbpe
  compare-tokenizers` test continued to parse and validate the full JSON schema.
- Full Python suite - 45 passed. Ruff format/lint, strict mypy, and Git
  whitespace checks passed.

- Boundary-safe end-to-end rebuild - froze the lists, trained two independent
  families through 6,080/8,192/16,384, exported byte-identical artifacts,
  validated checksums, and proved all pre-existing canonical,
  source-adjudicated, ablation, and Plain-BPE artifact hashes unchanged.
- Standard-runtime hard audit - zero missed boundaries at all three sizes over
  the five guaranteed forms; lowercase `kabukasan` emitted exactly
  `ka + bukas + an` and title-case emitted `Ka + bukas + an` at every size.
- Full silver diagnostics (not independent evaluation) - exact one-token-per-
  segment agreement was 1,153/4,914 types at 6,080, 1,336/4,914 at 8,192, and
  1,776/4,914 at 16,384. Full-list missed-boundary type counts were 1,715,
  1,739, and 1,788 respectively, confirming the guarantee must not be broadened.
- `prop2` installation - editable reinstall created `.venv/Scripts/prop2.exe`;
  activated-venv PATH resolves bare `prop2`, help exposes 6K/8K/16K and optional
  text, and real word/sentence comparisons passed without a runtime lexicon.
- Full Python suite - 44 passed. Ruff format/lint, strict mypy (including the
  experiment runner), Python compilation, and Git whitespace checks passed.

- `prop` entry point - editable reinstall created `.venv/Scripts/prop.exe`; an
  activated-venv PATH resolves bare `prop` to the project executable and help
  exposes all three sizes, both conditions, optional text, and `--root`.
- Lexicon-free contract test - paper-aligned comparison passed while
  `load_lexicon` was replaced with a failing sentinel, proving the path does not
  consult runtime morphology.
- All six real `prop` pairings passed with exact vocabulary sizes and
  `lexicon_used_at_runtime: false`. Default `kabukasan` and a quoted full
  sentence both passed.
- Real paper-aligned `kabukasan` outputs - original matches plain at every
  size; experimental emits `kab + u + kas + an` at 6,080,
  `kab + u + kas + an` at 8,192, and `kab + u + kasan` at 16,384, versus plain
  `kab + u + kasan`, `kabu + kasan`, and `kabukasan` respectively.
- Full Python suite - 37 passed. Ruff format/lint, strict mypy, and Git
  whitespace checks passed.

- `comp` entry point - editable reinstall removed `compare.exe`, created
  `.venv/Scripts/comp.exe`, and an activated-venv PATH resolved bare `comp` to
  the project executable rather than Windows' system utility.
- All six real `comp` pairings passed: 6K/8K/16K resolved to
  6,080/8,192/16,384 respectively for both original and experimental
  conditions. Experimental `kabukasan` differed from plain at every size.
- Focused CLI tests - 10 passed. Ruff format/lint, strict mypy, and Git
  whitespace checks passed.

- Editable install - refreshed successfully with `uv pip install --editable .`;
  `.venv/Scripts/comp.exe` exists and exposes the documented help contract.
- Shorthand unit coverage - all six path mappings, default `kabukasan`, and an
  explicit sentence argument passed.
- Real shorthand smoke tests - all six size/condition commands passed with
  matched vocabulary sizes; `compare 8k original` defaulted correctly and
  `compare 8k experimental "Bukas na datang ing pangulo."` preserved the full
  sentence.
- Full Python suite - 35 passed. Ruff format/lint, strict mypy, Python
  compilation, and Git whitespace checks passed.

- Shared Plain-BPE gate - original, source-adjudicated, and cleared plain
  streams have identical surface/kind/frequency counts; the plain stream has
  no protected boundaries and retains SHA-256 `c8aeadd8...`.
- Plain training - 8,192 and 16,384 reached exactly with 6,600 and 14,792
  merges; both artifacts have the correct plain-BPE type, distinct merge files
  from both MorphBPE conditions, valid checksums, and lossless runtime round trips.
- Preservation gate - all eight known 6,080 artifacts and all four existing
  8K/16K MorphBPE artifacts were hash-identical before and after plain training.
- Real comparisons - all four size-matched CLI pairings succeeded. On
  `kabukasan`, source-adjudicated MorphBPE emitted `ka + bukas + an`; plain BPE
  emitted `kabu + kasan` at 8,192 and `kabukasan` at 16,384.

- Vocabulary ablation - both conditions reached 8,192 and 16,384 exactly;
  merge counts were 6,600 and 14,792 from the shared 1,592-entry initial
  inventory, with zero protected-boundary merge violations.
- All four new artifacts - checksum inventory passed, standalone runtime loaded,
  and `Bukas na datang ing pangulo.` round-tripped losslessly.
- Preservation gate - eight known 6,080 candidate, selected, rebuild, and plain
  artifact directories were hash-identical before and after training.
- Ablation runner - Ruff format/lint, strict mypy, and Python compilation passed.
- Focused BPE/artifact runtime/CLI tests - 13 passed.
- Git whitespace check - passed; Git still warns about two unrelated,
  pre-existing inaccessible pytest cache directories.

- OCR manifest - 14 immutable source records, 3,445 page files, 453 OCR
  attempts, 437 OCR-selected pages, and zero OCR runtime errors.
- New source hashes - all four PDFs recomputed and matched the recorded
  SHA-256 values.
- Visual evidence checks - verified the relevant `bukas`/`bucas`, `datang`,
  `pangulo`, `pangulu`, `pamuntuk`, `presidente`, `na`, and Richards affix rows
  against rendered PDF pages.
- Adjudication queue - 12 unique CSV rows parsed; every source ID resolves to the
  OCR manifest.
- Preview morphology - adding only `bukas` to an in-memory copy of the current
  lexicon makes `Bukas` a protected root; `pangulo` correctly remains unchanged.
- Git whitespace check - passed for the new report and evidence queue; existing
  worktree line-ending warnings remain unrelated.
- Focused Python tests - 14 passed across CLI, pre-tokenizer, and morphology.
- Ruff - passed for the affected CLI and test files.
- Mypy strict - passed for the affected CLI source.
- Real CLI - sentence pre-tokenization succeeded for the reported sentence;
  `Kasulatan ya.` rendered as `Ka || sulat || an ya.` with correct offsets.
- Git whitespace check - passed.
- Dataset/ZIP final verification - passed; train 26,268, validation 3,284,
  test manifest count 3,284 with content unparsed.
- Lexicon - 1,478 root keys, 1,494 surfaces, 20 operational compounds,
  fingerprint `02a9886...b03daba`.
- Full Python/Rust parity - 154,446/154,446 exact word types, zero discrepancy.
- Training - all three targets reached; zero protected-boundary violations.
- Validation - 3,284 records; selected 6,080 at distance 0.2647229439611416.
- Final rebuild - two runs, nine byte-identical files and equal fingerprints.
- Artifact validation - checksums match; reload succeeded; vocabulary 6,080.
- Clean runtime - passed with dataset/lexicon absent; unknown ID 1 confirmed.
- Python tests - 26 passed.
- Rust tests - 2 passed; doc-test suite passed.
- Ruff lint - passed for `src runtime tests scripts`; format check passed for
  all 31 Python files.
- Mypy strict - passed for 23 source/runtime modules.
- Colab notebook - valid JSON; all 6 code cells compiled.
- NLLB export - contract/adapter exported; no model downloaded or trained.
- Isolated base-input verification - canonical lexicon, prepared stream,
  dataset, train-file, manifest, and inherited-selection fingerprints matched
  the frozen policy before every stage.
- Isolated lexicon - added three provisional roots (`bukas`, `pangulo`,
  `presidente`) and one exact historical variant (`bucas`); Richards rows
  `ocr-010` through `ocr-012` remained held and nonoperational.
- Reconstructed training morphology - 143,529/143,529 word types had exact
  Python/Rust parity. Five types/77 occurrences gained protected boundaries;
  no unrelated surface, kind, or frequency changed.
- Isolated candidate training - all 1,656/3,008/6,080 targets reached; largest
  model learned 4,488 merges; zero protected-boundary violations.
- Isolated selection - inherited the precommitted 6,080 target and explicitly
  records `current_validation_re_evaluated: false` rather than inventing a new
  metric from the missing validation CSV.
- Isolated finalization - two fresh builds were byte-identical; candidate model
  files matched the final files; artifact checksums/reload passed; diagnostic
  sentence round-trip passed.
- Real experimental `segment` CLI - all sentence words report
  `protected_root`, including `Bukas` and `pangulo`, with no internal boundary.
- Python tests - 27 passed using a Python 3.13 Windows directory-mode workaround
  for pytest's sandbox-incompatible `0o700` temporary directory creation.
- Experiment script - Ruff and strict mypy passed; git whitespace check passed.
- Plain-BPE control - exact same 143,665 prepared surface/kind sequences and
  3,182,053 occurrences; cleared 52,533 protected boundary positions over
  42,000 occurrences/2,634 types; retained the 1,588-character inventory and
  6,080 target.
- Plain-BPE training - two independent 6,080-entry/4,488-merge builds were
  byte-identical; checksum validation and runtime round-trip passed; artifact
  fingerprint `83630d8552a4af67ad2963e8a1a2c1c56a3be18eecb2afcb2ab1987cfc7bae59`.
- Matched comparison - both real artifacts have vocabulary 6,080 and different
  merge files. The reported sentence has identical visible pieces under both;
  `kabukasan` differs: plain BPE emits `kab + u + kasan`, while morphology-aware
  MorphBPE emits `ka + bukas + an` and records boundaries 2/7.
- Full Python tests after comparison changes - 28 passed. Ruff format/lint,
  strict mypy, artifact validation, real CLI comparisons, and git whitespace
  checks passed.
- Original implementation - manifest confirms vocabulary 6,080, 4,488 merges,
  and fingerprint `d3974f566756314f961a678a6bbf665a4ed3ecd2e64a82826c01950aa3e0e14e`.
  The shared plain stream exactly matches its surface/kind/frequency inputs.
- Original real comparison - for `kasulatan`, plain BPE emits one piece
  (`kasulatan`), while morphology-aware original MorphBPE emits
  `ka + sulat + an` with protected boundaries 2/7. Both artifact checksum and
  reload validations passed at vocabulary 6,080.

## Open risks and next steps

- **Phase 3 selection is done but the reference is silver.** Every "do not
  select a vocab/penalty without an independent development/test morphology
  split" caveat below (v3, v4 weighted grid, stochastic, vocab_ablation) is
  now *actioned* -- `experiments/tokenizer_selection_v1/` provides that
  split and `penalty-8 @ 6,080` is selected on it -- BUT the reference is
  silver + partial user adjudication, not native-speaker gold, and 638/650
  of its surfaces are in the tokenizer's own training corpus (fine for BPE,
  but not a from-scratch generalization test). The portable claims are the
  *rankings* (penalty monotone; smaller vocab better for boundary
  retention; plain << hard-constrained << weighted), not the absolute F1.
  A native-speaker-reviewed morphology gold set and the downstream
  BLEU/chrF++ comparison (Phase 6) remain the real arbiters before any
  thesis-level effectiveness claim.
- **Phase 5 tokenizer choice -- RESOLVED 2026-08-28 (Phase 3 session):
  run both.** Phase 3 measured the committed hard-constrained `morphbpe`
  condition as the weakest MorphBPE variant on held-out morphology quality
  (0.27 DEV / 0.15 TEST, ~plain BPE). User decided Phase 5 integrates
  **both** `morphbpe` (paper-faithful) and `penalty-8` (best) with NLLB
  under identical training controls, vocab 6,080 for both -- accepting the
  doubled Phase 5/6 Colab cost for a paper-faithful result plus a best-case
  result vs NLLB-native.
- `experiments/parallel_extraction_v1`'s 500-sentence Gemini batch
  (`resources/gemini_kapampangan_sentence_batch.md`) has had only a
  mechanical word-attestation check run against it, per explicit user
  scoping decision -- no sentence has been judged for grammatical
  correctness or meaning accuracy, and none has been added to the pair
  dataset. The confirmed `Bagaman`/`Maski`/`Agyang` and `sasakyan`/
  `saskyan` inconsistencies show the batch is not uniformly reliable even
  where individual words are attested. Before any sentence from this batch
  is used for anything beyond illustration, it needs native-speaker/
  linguist review -- the same standing requirement this project has always
  held for canonical/thesis-level claims, not a new bar invented for this
  batch. A reviewer-ready CSV (`reports/gemini-batch-review-sheet.csv`) was
  sent to the user 2026-08-28 for an external reviewer; **this review runs
  concurrently with Phase 3 and Phase 4 of the wider mandate** (neither has
  any dependency on translation-pair data) and only actually needs to be
  in hand before Phase 5 (fine-tuning needs trustworthy training data as
  input) -- do not block Phase 3/4 waiting on it, but do check whether it
  has come back before starting Phase 5.
- `experiments/parallel_extraction_v1`'s 182 externally-sourced vocabulary
  pairs (`reports/external-vocab-pairs.csv`) are verified against this
  project's own existing evidence and, as of 2026-08-28, the four
  previously-uncorroborated exclusions and the item 118 conflict have all
  been directly checked against Forman/Bergano/Samson full text (see the
  2026-08-28 Decisions entry) -- but the pairs still haven't been
  spot-checked by the user the way the 27 PLD-derived sentence pairs were,
  and many still rest on this reviewer's own linguistic judgment beyond
  the dictionary-checked items (the `dictionary_attested`/`pld_corroborated`
  tiers confirm a word FORM is real, not that every specific
  meaning/pairing claimed is exactly right). `palakingkingan`/`palasingsingan`
  (item 118, ring finger) remains genuinely unattested by any of the three
  primary dictionaries on either side of the dispute -- not resolved, just
  now confirmed as an actual gap in the written record rather than a
  dispute this project could settle by looking harder.
- `experiments/parallel_extraction_v1`'s 12 word-level Iso pairs have not
  yet been spot-checked by the user (only the 28 sentence-level pairs
  were reviewed, see the 2026-08-26 Decisions entry -- 1 rejected, 3
  annotated, 24 confirmed, net 27 remain). Do not treat the Iso pairs as
  more than this session's own close reading until reviewed. The 4
  remaining `medium`-confidence pairs (cross-domain and
  shared-root-but-different-word-class matches) deserve particular
  scrutiny -- they are real but looser matches than the 35
  `high`-confidence pairs.
- This is the final yield from this archive under the close-reading
  method: every identified candidate domain (13 matched + `Utt_Letter.txt`
  + `Iso_MinPairs.txt`) has now been fully read, not just an initial
  sample. 39 pairs is nowhere near the original mandate's ~13,000-pair
  training-scale target. This dataset is better framed as a small held-out
  gold evaluation set than as training-scale data. The path to genuine
  training-scale PAM-FIL data remains unresolved and needs a separate
  strategic decision with the user before Phase 3/5 assume any particular
  scale is available. The user said they will independently try to find
  more sentence pairs -- watch for that contribution in a future session
  and merge it additively into this experiment, not by overwriting.
- Ten `_Set02`/`_Set03`/`TGLNEW_*` files (400 PAM slots / 440 FIL slots --
  the largest shared-name block in the archive) were sampled, not
  exhaustively read, before being classified as non-parallel independent
  content. The sample was unambiguous in every case checked, but a full
  read has not been done and could in principle turn up an isolated
  translated sentence pair within them.
- Phase 1 triage (`translation_gold_v1`, `morphology_gold_v1`) is
  spot-checked but not exhaustively reviewed: the user reviewed a
  stratified sample (~46 of 900 rows), not every row. The new
  `F_conflicts_with_reconciliation_evidence` tier (97/650 morphology rows)
  is itself only mechanically derived from `word-evidence.csv` cross-checks
  and has not been individually reviewed beyond the sample. The MT-pair
  triage does not yet run the same reconciliation cross-check the
  morphology triage now has (it has no equivalent whole-corpus page-cited
  reconciliation resource to check against). Do not treat either triage's
  A/B tiers as gold before Phase 3 consumes them.
- Stochastic MorphBPE (`stochastic-p4-d0.1`/`d0.2`) improves both
  corpus-wide silver metrics monotonically with dropout rate, matching the
  same pattern already seen for the plain penalty grid -- but, exactly like
  that grid, this must not be read as "higher dropout is always better per
  word": `Sumulat` regresses from the correct `-um-` infix split to an
  incorrect one at both tested dropout rates, while other words improve or
  stay stable. No dropout_rate/penalty/vocabulary size is selected. Only
  two dropout rates (0.1, 0.2) and one penalty (4) were tried; a fuller
  grid (more rates, crossed with penalties 1/2/8) was not attempted and
  might behave differently. As with every other silver metric in this
  repository, do not present these numbers as a thesis-level effectiveness
  claim without an independent development/test morphology split and
  downstream translation evaluation.
- Viterbi/DAG decoding over the BPE-trained merge graph (proposal #4 from
  the architectural-upgrade discussion) was explicitly held off by the user
  and not attempted. It remains the most likely of the four originally
  proposed upgrades to directly fix the exact `misamban`/`Makisamba`-style
  bug pattern (a merge learned from unrelated corpus occurrences winning
  the greedy race at inference regardless of protected boundaries), because
  it would search for the best segmentation per word instead of committing
  greedily -- but it is also the largest departure from "this is BPE" and
  would need to be labeled as a genuinely new, distinct condition, not a
  MorphBPE variant, if built later.
- Unresolved: whether v4's CV-/V-reduplication and `ka`-full-reduplication
  rules fit the thesis proposal's literal Scope and Limitation sentence
  ("prefixation, infixation, suffixation, circumfixation and clitics...
  will not cover other morphological phenomena"), which does not name
  reduplication. User is thinking about this; no code change made pending
  their decision. If dropped, `EVIDENCE.md`/`REJECTED_ITEMS` and the audit
  report need updating and the corpus would need reprepare/retrain.
- Resolved: the real `facebook/nllb-200-distilled-600M` tokenizer
  (SentencePiece unigram-LM, not BPE) was fetched with explicit user
  permission and a first encode-time comparison against the paper's stated
  baseline now exists (see Decisions/Validation, 2026-08-22, and
  `experiments/expanded_morphology_v4/nllb_baseline_report.py`). The
  vocabulary-size/algorithm confound (item 1, originally noted here) was
  then addressed by `train_unigram_ablation.py`, a matched-vocabulary
  Unigram-LM control trained on this project's own corpus -- see the new
  Decisions/Validation entries above; result: vocabulary size/corpus
  exposure, not the Unigram-LM algorithm, appears to be the dominant driver
  of NLLB's lower fertility. That ablation's own training is disclosed as
  not byte-reproducible (third-party EM trainer characteristic). Still open:
  (1) only 3 fixed sentences + a 20-word deterministic prefix of the
  resegmentation audit were compared, not the full corpus, for either the
  native-NLLB or the Unigram-ablation comparison; (2) the actual downstream
  BLEU/chrF++ translation evaluation against real NLLB-200 inference remains
  the separate, much larger, already-tracked blocker below (parallel-data
  gap) -- this pass did not attempt it and NLLB-200's weights were never
  downloaded; (3) **RESOLVED 2026-08-31 (Phase 4)**: the source-embedding-swap
  approach (scaffolded in `nllb_contract.py`/`nllb_adapter.py`) was verified
  on the real `facebook/nllb-200-distilled-600M` weights (Colab T4) -- the
  encoder-side embedding CAN be un-tied from the shared
  encoder/decoder/output-projection matrix as the only trainable params,
  target/Filipino side provably unchanged, 7/8 checks pass; caveat is that
  `model.tie_weights()` re-ties the encoder so Phase 5 applies the swap
  after model load. See the 2026-08-31 Decisions entry +
  `nllb/phase4-architecture-verification.md`. [Original note kept for
  history:] the assumption "can the encoder-side embedding be un-tied from
  the shared matrix without disturbing the target side?" needed the actual
  ~2.4GB model weights to check
  -- explicitly not downloaded this session; held pending a future explicit
  user decision.
- MCF1 is this session's own operationalization, not a literal
  reproduction of Asgari et al. (2025) or the thesis's (unspecified)
  algorithm; treat its absolute values as this-repo-specific, and its
  monotonic trend across penalties (not the specific numbers) as the
  more portable finding.

- v4's weighted penalty grid improves the aggregate silver boundary F1
  monotonically (like v3's), but `Sumulat ako ng tula` regressing from
  `S + um + ulat` (penalties 1/2/4) to `Su + mu + lat` (penalty 8) at 8k shows
  this is not a per-word guarantee and higher is not always better for a
  specific word/size. Do not select penalty 8, or any penalty, without an
  independent development/test morphology split, exactly like
  `weighted_morphbpe_v3`'s own unresolved risk.
- No penalty/vocabulary configuration reaches the exact `mi + samba + n`
  target for `misamban` at standard runtime, even at penalty 8. The weighted
  score only demotes a global rank; it does not guarantee a specific
  occurrence's boundary survives at inference. A hard per-word guarantee
  would need a boundary-safe extension (like `boundary_safe_v1`) built on top
  of v4's stream, which has not been attempted.

- v4's rule set and its acceptance/rejection calls are this session's local-test
  linguistic judgment, informed by page-cited primary sources but not reviewed
  by a native speaker or Kapampangan linguist. Treat every accepted rule as
  provisional, exactly like every other experiment's silver/provisional
  labeling in this repository.
- v4's boundary F1/exact-type numbers are training-derived silver diagnostics
  measured against v4's own resegmentation output, not an independent
  held-out gold set; do not present them as an accuracy claim. No vocabulary
  size or condition is selected.
- Recursion in this analyzer is deliberately restricted to the `paN-`
  nominalizer and reduplication, because that is exactly where the reviewed
  sources show compositional stacking. Other affix combinations that may be
  genuinely compositional in Kapampangan (e.g. `paki-` or `maki-` over an
  already-affixed stem) were not investigated and are not modeled; do not
  assume the analyzer is exhaustively compositional.
- Deferred items (`mekipag-`, `peN-`/`piN-`, tense-conditioned vowel
  alternation, `min-` vs `men-`, vowel-length marking, a general `d->r` rule,
  and the `-ng` linker) remain genuinely open; see `EVIDENCE.md` for what
  would be needed to operationalize each one safely.
- The full-corpus regression scan (see Decisions) found 211 words where a v2
  boundary was not preserved; all inspected cases were explainable (new
  genuine ambiguity, or a stale v2-only inconsistency corrected by v4's full
  fresh resegmentation), but the full 211-row list has not been individually
  reviewed by a linguist. `runs/segmentations/resegmentation-audit.jsonl`
  contains every changed row with both v2 and v4 boundaries for that review.
- The v2 lexicon (reused unmodified here) still contains some low-quality,
  automatically-scraped short entries; v4 added a length-3 floor to its own
  new hypothesis mechanisms but did not audit or clean the underlying
  lexicon, which is out of scope (v4 adds rules, not roots).

- V3 improves the complete silver audit monotonically as the penalty increases,
  but also raises fertility. Do not select penalty 8 or claim effectiveness from
  these reused training-derived relationships. Freeze independent morphology
  development/test sets, choose penalty/vocabulary on development only, and
  confirm the final comparison through downstream translation BLEU/chrF++/COMET
  with identical training controls and multiple seeds.
- The weighted score is a thesis extension, not Algorithm 1 verbatim. Report
  Plain BPE, paper-aligned MorphBPE, weighted MorphBPE, and any runtime segmenter
  cascade as separate conditions.

- V2 decisions are conservative external-source-supported silver data, not an
  independent native-speaker/linguist gold set. Before thesis-level linguistic
  claims, review the 1,197 relationships and build a disjoint held-out gold set.
- The 6,080/8,192/16,384 candidates remain unselected because the raw validation
  split is unavailable. Select vocabulary/condition only with held-out
  morphology plus downstream translation BLEU/chrF++/COMET-style evaluation,
  using identical translation data and training controls.
- Context-free standard BPE cannot guarantee every mutually conflicting exact
  segmentation. Report `v2prop2` as a four-form closed-set extension, not a
  solution for every corpus word; use `v2prop` for the source-enriched
  paper-runtime experiment and original `prop` for replication.

- The internet pass narrows the adjudication queue but does not provide gold
  segmentation: 5,838 words have one exact matched root hypothesis and 117
  have multiple exact matched hypotheses, yet a root match alone does not prove
  an affix relationship (for example, a name ending in `an` can accidentally
  reconstruct an attested short root). Review these rows before retraining.
- 114,763 word types remain unmatched by the indexed sources. They include
  low-frequency forms, code-switching, names, OCR/encoding artifacts, and
  potentially valid Kapampangan derivations absent from the conservative
  frozen rule set. Do not silently discard or promote them.
- The next safe step is a reviewed adjudication file that distinguishes direct
  roots, supported derivations, lexicalized words, and corpus noise. Only then
  rebuild an isolated lexicon and train new `prop`/`prop2` candidates; retain a
  held-out morphology set and downstream translation evaluation.

- `prop2` is a useful controlled extension, not the primary thesis replication.
  Report `prop` as the paper-training baseline and `prop2` as an ablation or
  extension; do not replace held-out evaluation with the training-derived list.
- The five-form hard audit proves only closed-set preservation. The complete
  silver list still contains many runtime boundary disagreements, and identical
  surface strings or conflicting analyses cannot always be satisfied by one
  context-free standard BPE merge table without runtime metadata.
- Exact one-token-per-morpheme output is stronger than boundary preservation.
  `kabukasan` is an explicit regression, but other safe forms may still split
  within a morpheme. Use human-adjudicated held-out morphology and downstream
  translation metrics before selecting this condition or a vocabulary size.

- Standard paper-aligned inference provides a learned statistical bias, not a
  hard per-word boundary guarantee. The observed 16K experimental output
  `kab + u + kasan` crosses the adjudicated `ka | bukas | an` boundaries at
  runtime; measure this through held-out morphology metrics rather than
  silently substituting the stricter `comp` output.

- The `comp` command resolves to this project only while its virtual environment
  is activated (or when invoking `.venv/Scripts/comp.exe` explicitly).
  Otherwise Windows' unrelated file-comparison `comp.exe` may be selected.

- The 8,192/16,384 candidates have not been evaluated or selected on held-out
  validation data. Do not replace either 6,080 selected artifact based only on
  successful training.
- Matched Plain-BPE controls now exist for both ablation sizes, but no held-out
  metric has selected among 6,080, 8,192, and 16,384.

- The user's adjudication authority applies only to this isolated local test.
  A native speaker or Kapampangan linguist must still approve `pangulo` before
  any canonical or thesis-level lexical claim. Do not infer `pang + ulo`.
- Richards supports a contextual time-enclitic reading of standalone `na`, but
  the current diagnostic labels it as a protected root. Decide whether the
  thesis method permits contextual token classification before changing code.
- Before canonical promotion, restore the raw portable dataset inputs, add the
  page-cited evidence to the source reference tables, and run true validation
  candidate selection. The isolated artifact inherits 6,080 because the raw
  validation CSV is unavailable.
- Runtime BPE currently emits `Bu + kas` and `pang + ulo` for the diagnostic
  sentence. These are allowed within-root statistical pieces, not the output of
  `segment`; consumers must not treat tokenizer pieces as gold morphemes.
- The current NLLB source adapter's artifact-only runtime is aligned with the
  paper and thesis proposal. Do not add runtime morphology to the primary
  downstream condition. Standard inference can still cross a boundary in an
  individual word, so evaluate morphological alignment statistically rather
  than claiming a hard per-word guarantee; treat runtime-constrained inference
  only as a separately labelled extension.
- The full OCR corpus and page images remain ignored local outputs under
  `runs/source-ocr/`; only the evidence report and adjudication queue are
  suitable for the repository.
- Sentence support does not broaden conservative lexicon/rule coverage; words
  without one valid analysis remain explicitly `unchanged`. In the isolated
  experiment, `Bukas` and `pangulo` are instead provisional protected roots.
- Formal test metrics remain blocked until morphology references are
  linguist/native-speaker adjudicated and all development choices are frozen.
- NLLB work remains blocked: 45 Tagalog-labeled pairs do not meet approximately
  13,000 reviewed PAM-Filipino pairs/1,300 aligned tests; acquire and split
  suitable data first. **Update 2026-08-25**: those 45 pairs were located
  (`D:\DevTools\KapampanganTokenizer\...\parallel-pam-tgl.csv`) and turn out
  to be mislabeled (both columns are Tagalog text), not just small. A full
  read-only audit of `D:\Coding\thesis` and `D:\DevTools\KapampanganTokenizer`
  found no usable PAM-Filipino parallel data and no completed morphology
  gold standard anywhere -- see the Decisions entry above for the full
  findings, including the one credible path forward (a 48GB largely
  unprocessed raw PLD archive) and the user's chosen combined approach
  (AI-assisted triage of existing small candidate pools + spot-check,
  alongside a real extraction/alignment pipeline against the raw archive).
  This is now a multi-phase, multi-session undertaking, not a single-step
  unblock.
- Verify the future library exposes an independent source embedding without
  changing target embeddings/output projection, then freeze identical
  baseline/adapted controls before any model training.
- Public redistribution rights remain unresolved; treat outputs as local
  experimental research artifacts.
