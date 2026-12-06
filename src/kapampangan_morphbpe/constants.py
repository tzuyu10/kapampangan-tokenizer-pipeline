"""Artifact contract constants; linguistic rules live in morphology_v4."""

PACKAGE_VERSION = "0.1.0"
SCHEMA_VERSION = "1.0.0"

SPECIAL_TOKENS = (
    ("<pad>", 0, "pad"),
    ("<unk>", 1, "unk"),
    ("<s>", 2, "bos"),
    ("</s>", 3, "eos"),
)
