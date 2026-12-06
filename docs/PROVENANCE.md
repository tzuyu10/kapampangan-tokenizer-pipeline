# Presentation provenance

- Source branch: `MorphBPE/FullTokenizer`.
- Source commit: `d00db7cfe04aaab5ad2f28ff118afec75fbfd050`.
- Presentation branch: `presentation/tokenizer-only`.
- Artifact source: `webapp/backend/tokenizer/artifacts/morphbpe-penalty32/`.
- Artifact destination: `artifacts/morphbpe-penalty32/`.
- Fingerprint: `2dc38cb89b2b3545c134b43c932a1f343453372bdbaeea090900d5566d759ad1`.
- Frozen training stream SHA-256:
  `fc520e0e3359c3643b70f68f9a63521436be1dd4aac14b0adb1467238e3753c7`.
- All nine artifact files, including its historical card and manifest, are
  unchanged. Their historical wording is evidence, not a new selection claim.
- Runtime source: `webapp/backend/tokenizer/kapampangan_morphbpe_runtime/`;
  copied byte-for-byte into `src/kapampangan_morphbpe_runtime/`.
- Analyzer source: `experiments/expanded_morphology_v4/expanded_morphology.py`;
  promoted into `src/kapampangan_morphbpe/morphology_v4.py`. Imports and explanatory
  documentation changed; linguistic rules and analysis logic did not.
- Linguistic evidence: the original experiment's `EVIDENCE.md`, preserved as
  `MORPHOLOGY_EVIDENCE.md`. Historical paths in that evidence refer to the source
  commit, not to additional files shipped in this trimmed branch.
- Weighted trainer: retained scoring and merge logic from
  `src/kapampangan_morphbpe/weighted_bpe.py`.

`tests/fixtures/runtime-reference.json` was captured before removal of the web
app using its own runtime and deployed artifact. It stores 20 cases (including
special-token settings, unknown characters, Unicode normalization, punctuation,
and whitespace), token IDs in token records, offsets, decoding, and nine hashes.
Normal tests read this oracle; they never regenerate it. The capture script is
retained only to document how the baseline was obtained.

The original research workspace and its web app were not edited. This branch
does not retrain the deployed model or substantiate claims of linguistic gold,
universal optimality, unseen-boundary guarantees, or downstream translation gains.
