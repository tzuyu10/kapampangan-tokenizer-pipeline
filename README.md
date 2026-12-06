# Kapampangan MorphBPE: tokenizer presentation

This branch showcases **expanded v4 morphological segmentation**, **penalty-weighted
BPE training**, and **lexicon-free runtime tokenization**. The separate web app
runs on the other presentation device; it is intentionally absent here.

The included deployed **penalty-32** artifact has **6,080 vocabulary entries** and
**4,488 merges**. It is copied unchanged from the source web app. This cleanup
does not select a new winner, validate linguistic accuracy, or retrain that model.
See [provenance](docs/PROVENANCE.md) and [morphology evidence](docs/MORPHOLOGY_EVIDENCE.md).

## Run offline from the checkout

Python 3.11+ only: no Rust, Node, ML libraries, corpus download, or install needed.
Run these commands from this directory in PowerShell:

```powershell
$env:PYTHONPATH = "$PWD\src"
python -m kapampangan_morphbpe validate-artifact --artifact artifacts/morphbpe-penalty32
python -m kapampangan_morphbpe tokenize --artifact artifacts/morphbpe-penalty32 --text "misamban sulat"
python examples/walkthrough.py
```

The walkthrough creates `runs/demo/`: synthetic inputs, a protected training
stream, and a tiny toy artifact. It refuses an existing output directory; for a
repeat use `--output-dir runs/demo-2`. It prints morphology, penalty scores, toy
training output, and output from the unchanged deployed model side by side.
**Synthetic demonstrations are not linguistic gold or thesis results.**

Optional installation: `python -m pip install .` enables the equivalent
`kapampangan-morphbpe` command. Installation needs setuptools; source-checkout
execution above needs only the standard library. The wheel contains both Python
packages; pass the artifact directory explicitly (artifacts stay in the checkout).

## Presentation reading order

| Step | Code | What to explain |
|---|---|---|
| 1 | `src/kapampangan_morphbpe/pretokenizer.py` | NFC, whitespace, punctuation, original-surface spans |
| 2 | `src/kapampangan_morphbpe/morphology_v4.py` | Root evidence, affixes, ambiguity, surface and underlying morphemes |
| 3 | `src/kapampangan_morphbpe/prepare.py` | Training words become frequency-weighted sequences with protected boundaries |
| 4 | `src/kapampangan_morphbpe/weighted_bpe.py` | Allowed/crossing counts, penalty, ranked merge selection |
| 5 | `src/kapampangan_morphbpe/artifact.py` | Vocabulary, merge ranks, manifests, checksums |
| 6 | `src/kapampangan_morphbpe_runtime/tokenizer.py` | Inference from the learned artifact, no morphology lookup |

`bpe.py` retains model types and the constrained trainer as the zero-penalty
reference used by tests, not a separate research experiment. Historical model
sweeps, translation code, original Rust analyzer, and web app are not included.

## What the penalty actually does

```text
score(pair) = allowed_frequency(pair) - crossing_penalty * crossing_frequency(pair)
```

Counts are occurrence-weighted. With allowed=120 and crossing=100, `ab` scores
120 at penalty 0 but -3,080 at penalty 32. A competing `bx` with allowed=120 and
crossing=0 scores 120 in both cases. The penalty changes which pair is learned first.

- Training merges only allowed occurrences, never occurrences crossing a protected boundary.
- Negative scores are eligible when an allowed occurrence remains: penalty is ranking, not a cutoff.
- Ties use allowed frequency, then UTF-8 lexical pair order, deterministically.
- Penalty zero equals **constrained BPE**. It is not plain BPE when boundaries remain protected.
- Runtime has neither these boundaries nor the lexicon. It applies learned merges by rank;
  training protection does **not** guarantee correct unseen-word morpheme boundaries.
- The web app's step trace shows runtime BPE merges, not training-time morphological analysis.

## Inspect each stage

Run the walkthrough first to create the synthetic lexicon and prepared stream:

```powershell
python -m kapampangan_morphbpe pretokenize --text "misamban sulat!"
python -m kapampangan_morphbpe segment --lexicon runs/demo/inputs/lexicon.json --text "misamban"
python -m kapampangan_morphbpe prepare-training --dataset-root runs/demo/inputs --lexicon runs/demo/inputs/lexicon.json --output-dir runs/prepared-cli
python -m kapampangan_morphbpe train --prepared runs/prepared-cli/training-stream.jsonl --crossing-penalty 32 --vocab-size 20 --output runs/toy-cli
python -m kapampangan_morphbpe validate-artifact --artifact runs/toy-cli
python -m kapampangan_morphbpe tokenize --artifact runs/toy-cli --text "misamban"
python -m kapampangan_morphbpe decode --artifact artifacts/morphbpe-penalty32 2 3
```

`segment` reports surface `mi + samba + n`, underlying `mi- + samba + -an`,
and protected character offsets `[2, 7]` for the supplied fixture. The final
decode example contains only BOS/EOS, so it returns empty text; replace `2 3`
with IDs returned by `tokenize` to decode those tokens.

Training defaults to penalty 32 and vocabulary 6,080. A small corpus may not
reach that size; the command fails explicitly without exporting a smaller model.
Output directories must be new, preventing accidental artifact overwrite.

### External full-training inputs

- Preparation reads only `<dataset-root>/data/train.csv`, with `id,text` headers
  and unique nonempty IDs. Text is NFC-normalized. Validation and test are never opened.
- Supply a fingerprinted lexicon with `roots`, `compounds`, and `spelling_variants`.
  Entries use `comparison_key`; compounds require `operational: true`.
  `lexicon_fingerprint` is SHA-256 of sorted compact UTF-8 JSON excluding that field.
- Prepared JSONL stores `surface`, `protected_boundaries`, `kind`, and `frequency`.
  If its sibling `training-stream-manifest.json` exists, training verifies its
  fingerprint and stream hash. Without it, training records the stream hash but
  cannot attest the origin or split of manually supplied records.
- Reproducing the deployed model requires its exact frozen training stream and
  controls, not merely rerunning the synthetic walkthrough. Input rights and
  research approval remain separate; no private corpus or lexicon is bundled.

## Limitations and checks

Unknown characters use the original model's `<unk>` behavior, not byte fallback;
their decoding may be replacement characters. NFC is not original-text recovery.
Morphological ambiguity leaves the word unsplit rather than inventing one analysis.
Historical evidence contains provisional/non-gold references and is not upgraded by this branch.

```powershell
python -m pip install ".[dev]"
python -m pytest
python -m ruff check src tests examples scripts
python -m mypy
```

Tests cover artifact identity, captured runtime output, surface reconstruction,
ambiguity, penalty ranking, deterministic ties, held-out isolation, CLI training,
corruption rejection, and inference without training dependencies.
