"""Convert training text into frequency-weighted, v4-protected sequences."""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path
from typing import cast

from .dataset import read_training_records
from .lexicon import load_lexicon
from .models import PreparedSequence, PretokenKind
from .morphology_v4 import ExpandedMorphologicalSegmenter
from .pretokenizer import pretokenize_normalized
from .serialization import fingerprint, sha256_file, stable_compact_json, write_json


def prepare_training_stream(
    dataset_root: Path,
    lexicon_path: Path,
    output_dir: Path,
) -> dict[str, object]:
    lexicon = load_lexicon(lexicon_path)
    segmenter = ExpandedMorphologicalSegmenter(lexicon)
    counts: Counter[tuple[str, tuple[int, ...], PretokenKind]] = Counter()
    records = 0
    for record in read_training_records(dataset_root):
        records += 1
        for token in pretokenize_normalized(record.text):
            boundaries = (
                segmenter.segment(token.surface).protected_boundaries
                if token.kind == "word"
                else ()
            )
            counts[(token.surface, boundaries, token.kind)] += 1
    if not counts:
        raise ValueError("training corpus contains no tokens")
    output_dir.mkdir(parents=True, exist_ok=False)
    stream_path = output_dir / "training-stream.jsonl"
    with stream_path.open("w", encoding="utf-8", newline="\n") as stream:
        for (surface, boundaries, kind), frequency in sorted(counts.items()):
            stream.write(
                stable_compact_json(
                    {
                        "surface": surface,
                        "protected_boundaries": list(boundaries),
                        "kind": kind,
                        "frequency": frequency,
                    }
                )
                + "\n"
            )
    body: dict[str, object] = {
        "schema_version": "1.0.0",
        "segmentation_engine": "expanded_morphology_v4",
        "input_train_sha256": sha256_file(dataset_root / "data" / "train.csv"),
        "lexicon_fingerprint": lexicon.lexicon_fingerprint,
        "lexicon_file_sha256": sha256_file(lexicon_path),
        "training_records": records,
        "unique_prepared_sequences": len(counts),
        "stream_sha256": sha256_file(stream_path),
        "held_out_test_used": False,
    }
    document = {**body, "manifest_fingerprint": fingerprint(body)}
    write_json(output_dir / "training-stream-manifest.json", document)
    return document


def load_prepared_stream(path: Path) -> list[PreparedSequence]:
    sequences: list[PreparedSequence] = []
    with path.open(encoding="utf-8") as stream:
        for line_number, line in enumerate(stream, 1):
            if not line.strip():
                continue
            value = json.loads(line)
            if not isinstance(value, dict):
                raise ValueError(f"prepared stream line {line_number} is not an object")
            surface, boundaries = value.get("surface"), value.get("protected_boundaries")
            kind, frequency = value.get("kind"), value.get("frequency")
            if (
                not isinstance(surface, str)
                or not isinstance(boundaries, list)
                or not all(type(item) is int for item in boundaries)
                or kind not in {"word", "whitespace", "punctuation", "symbol"}
                or type(frequency) is not int
            ):
                raise ValueError(f"malformed prepared stream line {line_number}")
            sequences.append(
                PreparedSequence(
                    surface,
                    tuple(boundaries),
                    cast(PretokenKind, kind),
                    frequency,
                )
            )
    return sequences
