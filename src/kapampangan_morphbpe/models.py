"""Surface-preserving token and weighted training sequence contracts."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

PretokenKind = Literal["word", "whitespace", "punctuation", "symbol"]


@dataclass(frozen=True, slots=True)
class Pretoken:
    surface: str
    start: int
    end: int
    kind: PretokenKind

    def __post_init__(self) -> None:
        if self.start < 0 or self.end < self.start:
            raise ValueError("invalid pretoken offsets")
        if self.end - self.start != len(self.surface):
            raise ValueError("pretoken offsets must use normalized code-point indices")


@dataclass(frozen=True, slots=True)
class PreparedSequence:
    surface: str
    protected_boundaries: tuple[int, ...]
    kind: PretokenKind
    frequency: int

    def __post_init__(self) -> None:
        if not self.surface:
            raise ValueError("prepared sequence surface may not be empty")
        if self.frequency <= 0:
            raise ValueError("prepared sequence frequency must be positive")
        if any(value <= 0 or value >= len(self.surface) for value in self.protected_boundaries):
            raise ValueError("protected boundary outside sequence")
        if tuple(sorted(set(self.protected_boundaries))) != self.protected_boundaries:
            raise ValueError("protected boundaries must be sorted and unique")


@dataclass(frozen=True, slots=True)
class CorpusRecord:
    identifier: str
    text: str
