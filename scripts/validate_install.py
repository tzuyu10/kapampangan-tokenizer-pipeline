"""Smoke-test a clean installed Python, outside the checkout and without PYTHONPATH."""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import tempfile
from pathlib import Path


def validate(python: Path, root: Path) -> None:
    environment = dict(os.environ)
    environment.pop("PYTHONPATH", None)
    artifact = root / "artifacts/morphbpe-penalty32"
    with tempfile.TemporaryDirectory(prefix="morphbpe-install-") as temporary:
        work = Path(temporary)

        def execute(arguments: list[str]) -> str:
            result = subprocess.run(
                [str(python), *arguments],
                cwd=work,
                env=environment,
                capture_output=True,
                text=True,
                check=True,
            )
            return result.stdout

        def cli(*arguments: str) -> dict[str, object]:
            return json.loads(execute(["-m", "kapampangan_morphbpe", *arguments]))

        assert cli("validate-artifact", "--artifact", str(artifact))["checksums_match"]
        assert cli("pretokenize", "--text", "misamban sulat!")["normalized_text"]
        run = work / "demo"
        execute(
            [
                str(root / "examples/walkthrough.py"),
                "--artifact",
                str(artifact),
                "--output-dir",
                str(run),
            ]
        )
        lexicon = run / "inputs/lexicon.json"
        cli("segment", "--lexicon", str(lexicon), "--text", "misamban")
        prepared, toy = work / "prepared-cli", work / "toy-cli"
        cli(
            "prepare-training",
            "--dataset-root",
            str(run / "inputs"),
            "--lexicon",
            str(lexicon),
            "--output-dir",
            str(prepared),
        )
        cli(
            "train",
            "--prepared",
            str(prepared / "training-stream.jsonl"),
            "--crossing-penalty",
            "32",
            "--vocab-size",
            "20",
            "--output",
            str(toy),
        )
        assert cli("validate-artifact", "--artifact", str(toy))["checksums_match"]
        encoded = cli("tokenize", "--artifact", str(toy), "--text", "misamban")
        assert encoded["decoded"] == "misamban"
        assert cli("decode", "--artifact", str(artifact), "2", "3")["text"] == ""
        execute(
            [
                "-I",
                "-c",
                "import sys; from pathlib import Path; "
                "from kapampangan_morphbpe_runtime import Tokenizer; "
                f"Tokenizer(Path({str(artifact)!r})); "
                "assert not any(n.startswith(('kapampangan_morphbpe.', 'torch', 'tokenizers')) "
                "for n in sys.modules)",
            ]
        )
        metadata = execute(
            [
                "-I",
                "-c",
                "from importlib.metadata import distribution; "
                "d=distribution('kapampangan-morphbpe'); "
                "print(d.read_text('WHEEL')); "
                "assert not any(str(p).endswith(('.pyd','.so','.dll')) "
                "for p in d.files)",
            ]
        )
        print(metadata.strip())
        print("PASS: all seven CLI commands, walkthrough, independent runtime, pure-Python install")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--python", type=Path, required=True)
    args = parser.parse_args()
    validate(args.python.resolve(), Path(__file__).resolve().parents[1])
