"""Fingerprint-checked training evidence; never imported by the runtime."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from .serialization import fingerprint, read_json


@dataclass(frozen=True, slots=True)
class TrainingLexicon:
    roots: frozenset[str]
    compounds: frozenset[str]
    variants: frozenset[str]
    lexicon_fingerprint: str

    @property
    def valid_hosts(self) -> frozenset[str]:
        return self.roots | self.variants


def load_lexicon(path: Path) -> TrainingLexicon:
    document = read_json(path)
    if not isinstance(document, dict):
        raise ValueError("training lexicon must be an object")
    recorded = document.get("lexicon_fingerprint")
    payload = {key: value for key, value in document.items() if key != "lexicon_fingerprint"}
    if not isinstance(recorded, str) or fingerprint(payload) != recorded:
        raise ValueError("training lexicon fingerprint mismatch")

    def inventory(name: str, *, operational_only: bool = False) -> frozenset[str]:
        rows = document.get(name)
        if not isinstance(rows, list) or any(not isinstance(row, dict) for row in rows):
            raise ValueError(f"malformed lexicon inventory: {name}")
        keys: set[str] = set()
        for row in rows:
            if operational_only and not row.get("operational"):
                continue
            # Historical spelling evidence without a key is not an active host.
            key = row.get("comparison_key")
            if name == "spelling_variants" and key is None:
                continue
            if not isinstance(key, str) or not key:
                raise ValueError(f"invalid comparison key in {name}")
            keys.add(key)
        return frozenset(keys)

    return TrainingLexicon(
        inventory("roots"),
        inventory("compounds", operational_only=True),
        inventory("spelling_variants"),
        recorded,
    )
