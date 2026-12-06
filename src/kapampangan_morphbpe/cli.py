"""Small presentation CLI: training-time morphology versus lexicon-free BPE."""

from __future__ import annotations

import argparse
import json
from dataclasses import asdict
from pathlib import Path

from kapampangan_morphbpe_runtime import Tokenizer

from .artifact import export_tokenizer_artifact, validate_artifact_files
from .lexicon import load_lexicon
from .morphology_v4 import ExpandedMorphologicalSegmenter
from .prepare import load_prepared_stream, prepare_training_stream
from .pretokenizer import pretokenize
from .serialization import fingerprint, read_json, sha256_file
from .weighted_bpe import WeightedMorphBPETrainer


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    pretoken = commands.add_parser("pretokenize", help="NFC text and lossless token spans")
    pretoken.add_argument("--text", required=True)
    segment = commands.add_parser("segment", help="Training-time v4 morphological analysis")
    segment.add_argument("--text", required=True)
    segment.add_argument("--lexicon", type=Path, required=True)
    prepare = commands.add_parser("prepare-training", help="Read only data/train.csv")
    prepare.add_argument("--dataset-root", type=Path, required=True)
    prepare.add_argument("--lexicon", type=Path, required=True)
    prepare.add_argument("--output-dir", type=Path, required=True)
    train = commands.add_parser("train", help="Train weighted BPE from protected JSONL")
    train.add_argument("--prepared", type=Path, required=True)
    train.add_argument("--crossing-penalty", type=int, default=32)
    train.add_argument("--vocab-size", type=int, default=6080)
    train.add_argument("--output", type=Path, required=True)
    validate = commands.add_parser("validate-artifact", help="Verify inventory and runtime load")
    validate.add_argument("--artifact", type=Path, required=True)
    tokenize = commands.add_parser("tokenize", help="Lexicon-free runtime inference")
    tokenize.add_argument("--artifact", type=Path, required=True)
    tokenize.add_argument("--text", required=True)
    tokenize.add_argument("--add-special-tokens", action="store_true")
    decode = commands.add_parser("decode", help="Decode IDs using the artifact vocabulary")
    decode.add_argument("--artifact", type=Path, required=True)
    decode.add_argument("ids", type=int, nargs="*")
    return parser


def _train(args: argparse.Namespace) -> dict[str, object]:
    if args.output.exists():
        raise ValueError("output already exists; choose a new directory to protect artifacts")
    prepared_hash = sha256_file(args.prepared)
    manifest_path = args.prepared.with_name("training-stream-manifest.json")
    provenance: dict[str, object] = {"training_stream_sha256": prepared_hash}
    if manifest_path.exists():
        manifest = read_json(manifest_path)
        if not isinstance(manifest, dict) or manifest.get("stream_sha256") != prepared_hash:
            raise ValueError("prepared stream manifest/hash mismatch")
        body = {key: value for key, value in manifest.items() if key != "manifest_fingerprint"}
        if manifest.get("manifest_fingerprint") != fingerprint(body):
            raise ValueError("prepared manifest fingerprint mismatch")
        provenance["preparation_manifest"] = manifest
    models, report = WeightedMorphBPETrainer(
        load_prepared_stream(args.prepared),
        args.crossing_penalty,
    ).train([args.vocab_size])
    if args.vocab_size not in models:
        raise ValueError(
            f"vocabulary target {args.vocab_size} unreachable; "
            f"stopped at {report['final_vocabulary_size']}; no artifact exported"
        )
    # Never stamp a toy/custom training run with the original research dataset ID.
    metadata: dict[str, object] = {
        **provenance,
        "dataset_fingerprint": f"prepared-sha256:{prepared_hash}",
        "crossing_penalty": args.crossing_penalty,
        "merge_score": "allowed_frequency-crossing_penalty*crossing_frequency",
        "lexicon_used_at_runtime": False,
        "selection_performed": False,
        "evidence_status": "local_training_not_research_validation",
    }
    exported = export_tokenizer_artifact(models[args.vocab_size], args.output, metadata=metadata)
    return {"artifact": exported, "training_report": report}


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    result: object
    try:
        if args.command in {"pretokenize", "segment"}:
            normalized, tokens = pretokenize(args.text)
            if args.command == "pretokenize":
                result = {"normalized_text": normalized, "tokens": [asdict(t) for t in tokens]}
            else:
                analyzer = ExpandedMorphologicalSegmenter(load_lexicon(args.lexicon))
                result = {
                    "normalized_text": normalized,
                    "stage": "training_morphology",
                    "tokens": [
                        {
                            **asdict(t),
                            "analysis": analyzer.segment(t.surface).to_dict()
                            if t.kind == "word"
                            else None,
                        }
                        for t in tokens
                    ],
                }
        elif args.command == "prepare-training":
            result = prepare_training_stream(args.dataset_root, args.lexicon, args.output_dir)
        elif args.command == "train":
            result = _train(args)
        elif args.command == "validate-artifact":
            result = {
                **validate_artifact_files(args.artifact),
                "vocabulary_size": Tokenizer(args.artifact).vocabulary_size,
            }
        elif args.command == "tokenize":
            tokenizer = Tokenizer(args.artifact)
            encoding = tokenizer.encode(args.text, add_special_tokens=args.add_special_tokens)
            result = {
                **asdict(encoding),
                "ids": encoding.ids,
                "decoded": tokenizer.decode(encoding.ids),
            }
        else:
            result = {"text": Tokenizer(args.artifact).decode(args.ids)}
    except (OSError, ValueError, KeyError) as error:
        parser.exit(2, f"error: {error}\n")
    print(json.dumps(result, ensure_ascii=True, indent=2, sort_keys=True))
    return 0
