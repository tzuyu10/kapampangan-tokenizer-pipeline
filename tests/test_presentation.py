from __future__ import annotations

import json
import subprocess
import sys
from dataclasses import asdict
from pathlib import Path

import pytest

from kapampangan_morphbpe.artifact import validate_artifact_files
from kapampangan_morphbpe.cli import build_parser, main
from kapampangan_morphbpe.prepare import load_prepared_stream, prepare_training_stream
from kapampangan_morphbpe.serialization import fingerprint, sha256_file, write_json
from kapampangan_morphbpe_runtime import Tokenizer

ROOT = Path(__file__).resolve().parents[1]
ARTIFACT = ROOT / "artifacts" / "morphbpe-penalty32"


def test_deployed_artifact_and_runtime_match_pre_cleanup_oracle() -> None:
    reference = json.loads((ROOT / "tests/fixtures/runtime-reference.json").read_text())
    assert {p.name: sha256_file(p) for p in ARTIFACT.iterdir()} == reference["artifact_sha256"]
    assert validate_artifact_files(ARTIFACT)["checksums_match"]
    tokenizer = Tokenizer(ARTIFACT)
    assert tokenizer.vocabulary_size == 6080
    for row in reference["cases"]:
        encoding = tokenizer.encode(row["text"], add_special_tokens=row["add_special_tokens"])
        assert json.loads(json.dumps(asdict(encoding))) == row["encoding"]
        assert tokenizer.decode(encoding.ids) == row["decoded"]


def test_runtime_import_is_independent() -> None:
    code = (
        "import sys; from pathlib import Path; "
        "from kapampangan_morphbpe_runtime import Tokenizer; "
        f"Tokenizer(Path({str(ARTIFACT)!r})); "
        "assert not any(x.startswith(('kapampangan_morphbpe.', 'torch', 'tokenizers')) "
        "for x in sys.modules)"
    )
    subprocess.run([sys.executable, "-c", code], check=True)


def test_defaults_and_cli_inference(capsys: pytest.CaptureFixture[str]) -> None:
    args = build_parser().parse_args(["train", "--prepared", "x", "--output", "y"])
    assert (args.crossing_penalty, args.vocab_size) == (32, 6080)
    main(["pretokenize", "--text", "misamban"])
    capsys.readouterr()
    main(["validate-artifact", "--artifact", str(ARTIFACT)])
    capsys.readouterr()
    main(["tokenize", "--artifact", str(ARTIFACT), "--text", "misamban"])
    result = json.loads(capsys.readouterr().out)
    main(["decode", "--artifact", str(ARTIFACT), *map(str, result["ids"])])
    assert json.loads(capsys.readouterr().out)["text"] == "misamban"


@pytest.fixture
def inputs(tmp_path: Path) -> tuple[Path, Path]:
    dataset = tmp_path / "inputs"
    (dataset / "data").mkdir(parents=True)
    (dataset / "data/train.csv").write_text("id,text\n1,misamban sulat\n2,masulat sulat\n")
    (dataset / "data/test.csv").write_bytes(b"\xff")
    (dataset / "data/validation.csv").write_bytes(b"\xff")
    payload = {
        "roots": [{"comparison_key": s} for s in ("samba", "sulat")],
        "compounds": [],
        "spelling_variants": [],
        "evidence_status": "synthetic",
    }
    lexicon = dataset / "lexicon.json"
    write_json(lexicon, {**payload, "lexicon_fingerprint": fingerprint(payload)})
    return dataset, lexicon


def test_training_workflow_and_failures(
    inputs: tuple[Path, Path],
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    dataset, lexicon = inputs
    prepared, output = tmp_path / "prepared", tmp_path / "toy"
    main(["segment", "--lexicon", str(lexicon), "--text", "misamban"])
    assert json.loads(capsys.readouterr().out)["tokens"][0]["analysis"]["segments"] == [
        "mi",
        "samba",
        "n",
    ]
    main(
        [
            "prepare-training",
            "--dataset-root",
            str(dataset),
            "--lexicon",
            str(lexicon),
            "--output-dir",
            str(prepared),
        ]
    )
    capsys.readouterr()
    stream = prepared / "training-stream.jsonl"
    rows = load_prepared_stream(stream)
    assert next(r for r in rows if r.surface == "misamban").protected_boundaries == (2, 7)
    target = 4 + len({c for row in rows for c in row.surface}) + 1
    command = [
        "train",
        "--prepared",
        str(stream),
        "--vocab-size",
        str(target),
        "--output",
        str(output),
    ]
    main(command)
    result = json.loads(capsys.readouterr().out)
    assert result["artifact"]["dataset_fingerprint"].startswith("prepared-sha256:")
    tokenizer = Tokenizer(output)
    assert tokenizer.decode(tokenizer.encode("misamban").ids) == "misamban"
    with pytest.raises(SystemExit):
        main(command)
    with pytest.raises(FileExistsError):
        prepare_training_stream(dataset, lexicon, prepared)
    with pytest.raises(SystemExit):
        main(["train", "--prepared", str(stream), "--output", str(tmp_path / "too-large")])
    assert not (tmp_path / "too-large").exists()
    stream.write_text(stream.read_text() + "\n")
    with pytest.raises(SystemExit):
        main([*command[:-1], str(tmp_path / "tampered")])
    assert not (tmp_path / "tampered").exists()


def test_corrupt_artifact_rejected(toy_artifact: Path) -> None:
    (toy_artifact / "vocab.json").write_text("{}")
    with pytest.raises(ValueError, match="checksum"):
        Tokenizer(toy_artifact)


def test_invalid_prepared_types(tmp_path: Path) -> None:
    stream = tmp_path / "bad.jsonl"
    stream.write_text(
        json.dumps(
            {"surface": "ab", "protected_boundaries": [True], "kind": "word", "frequency": 1}
        )
    )
    with pytest.raises(ValueError, match="malformed"):
        load_prepared_stream(stream)
