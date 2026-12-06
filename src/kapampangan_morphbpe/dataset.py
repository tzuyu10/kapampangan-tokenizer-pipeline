"""Explicit training-split reader. Never discovers validation or test files."""

from __future__ import annotations

import csv
from collections.abc import Iterator
from pathlib import Path

from .models import CorpusRecord
from .normalization import normalize_text


def read_training_records(dataset_root: Path) -> Iterator[CorpusRecord]:
    path = dataset_root / "data" / "train.csv"
    csv.field_size_limit(2**31 - 1)
    seen: set[str] = set()
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != ["id", "text"]:
            raise ValueError("training CSV must have exactly id,text columns")
        for line, row in enumerate(reader, 2):
            identifier, text = row.get("id"), row.get("text")
            if not identifier or not text or None in row or identifier in seen:
                raise ValueError(f"invalid or duplicate training row at {path}:{line}")
            seen.add(identifier)
            yield CorpusRecord(identifier, normalize_text(text))
