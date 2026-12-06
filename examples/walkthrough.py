"""Offline mechanics demonstration, NOT reproduction of the research model."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

from kapampangan_morphbpe.artifact import export_tokenizer_artifact
from kapampangan_morphbpe.lexicon import load_lexicon
from kapampangan_morphbpe.models import PreparedSequence
from kapampangan_morphbpe.morphology_v4 import ExpandedMorphologicalSegmenter
from kapampangan_morphbpe.prepare import load_prepared_stream, prepare_training_stream
from kapampangan_morphbpe.serialization import fingerprint, write_json
from kapampangan_morphbpe.weighted_bpe import WeightedMorphBPETrainer
from kapampangan_morphbpe_runtime import Tokenizer


def create_inputs(root: Path) -> Path:
    """Generate fixtures, never derived research records."""
    (root / "data").mkdir(parents=True, exist_ok=False)
    payload = {
        "evidence_status": "synthetic_mechanics_only",
        "roots": [{"comparison_key": word} for word in ("samba", "sulat", "basa")],
        "compounds": [],
        "spelling_variants": [],
    }
    lexicon = root / "lexicon.json"
    write_json(lexicon, {**payload, "lexicon_fingerprint": fingerprint(payload)})
    with (root / "data" / "train.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["id", "text"])
        for index, text in enumerate(("misamban sulat", "masulat basa", "misamban masulat")):
            writer.writerow([f"synthetic-{index}", text])
    return lexicon


def run(output: Path, deployed: Path) -> None:
    output.mkdir(parents=True, exist_ok=False)
    lexicon = create_inputs(output / "inputs")
    print("SYNTHETIC MECHANICS DEMO - not research evidence or production retraining")
    analysis = ExpandedMorphologicalSegmenter(load_lexicon(lexicon)).segment("misamban")
    print("Morphology:", analysis.display, "| underlying:", analysis.underlying_display)
    print("Protected character offsets:", analysis.protected_boundaries)
    pairs = [
        PreparedSequence("ab", (1,), "word", 100),
        PreparedSequence("abx", (), "word", 120),
        PreparedSequence("ac", (), "word", 110),
    ]
    print("Penalty example: ab has allowed=120, crossing=100; bx has 120, 0.")
    for penalty in (0, 32):
        _, report = WeightedMorphBPETrainer(pairs, penalty).train([9])
        print(
            f"penalty={penalty}; ab score={120 - penalty * 100}; "
            f"selected: {report['selected_merge_samples']}"
        )
    prepared = output / "prepared"
    prepare_training_stream(output / "inputs", lexicon, prepared)
    trainer = WeightedMorphBPETrainer(load_prepared_stream(prepared / "training-stream.jsonl"), 32)
    target = len(trainer.vocabulary) + 3
    models, _ = trainer.train([target])
    artifact = output / "toy-artifact"
    export_tokenizer_artifact(
        models[target],
        artifact,
        metadata={
            "evidence_status": "synthetic_mechanics_only",
            "dataset_fingerprint": "synthetic",
            "crossing_penalty": 32,
            "lexicon_used_at_runtime": False,
        },
    )
    for label, path in (("TOY", artifact), ("DEPLOYED PENALTY-32", deployed)):
        tokenizer = Tokenizer(path)
        encoding = tokenizer.encode("misamban sulat")
        print(label, encoding.token_strings, encoding.ids, tokenizer.decode(encoding.ids))
    print("Generated inputs, preparation, and toy artifact:", output)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path("runs/demo"))
    parser.add_argument("--artifact", type=Path, default=Path("artifacts/morphbpe-penalty32"))
    args = parser.parse_args()
    run(args.output_dir, args.artifact)
