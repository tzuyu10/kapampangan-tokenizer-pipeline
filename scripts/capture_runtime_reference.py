"""Capture a pre-cleanup runtime oracle; not part of normal test execution."""

import argparse
import hashlib
import json
import sys
from dataclasses import asdict
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--runtime-root", type=Path, required=True)
parser.add_argument("--artifact", type=Path, required=True)
parser.add_argument("--output", type=Path, required=True)
args = parser.parse_args()
sys.path.insert(0, str(args.runtime_root.resolve()))
from kapampangan_morphbpe_runtime import Tokenizer  # noqa: E402

tokenizer = Tokenizer(args.artifact)
texts = [
    "",
    "misamban",
    "Sinulat ne ing lagyu na.",
    "kaligtasan magligtas",
    "Mas\u00e1nting! \u00f1",
    "Masa\u0301nting!",
    "a  b\r\n123\t!",
    "ma-sulat d'atang",
    "\U0001f642\U0010ffff",
    "<s> text </s>",
]
rows = []
for text in texts:
    for specials in (False, True):
        encoding = tokenizer.encode(text, add_special_tokens=specials)
        rows.append(
            {
                "text": text,
                "add_special_tokens": specials,
                "encoding": asdict(encoding),
                "decoded": tokenizer.decode(encoding.ids),
            }
        )
document = {
    "source_commit": "d00db7cfe04aaab5ad2f28ff118afec75fbfd050",
    "artifact_sha256": {
        p.name: hashlib.sha256(p.read_bytes()).hexdigest()
        for p in sorted(args.artifact.iterdir())
        if p.is_file()
    },
    "cases": rows,
}
args.output.parent.mkdir(parents=True, exist_ok=True)
args.output.write_text(json.dumps(document, indent=2, ensure_ascii=True) + "\n", encoding="utf-8")
print(f"Captured {len(rows)} cases and {len(document['artifact_sha256'])} file hashes")
