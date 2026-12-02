"""Name the Final Boss — entry program.

Writes one original final-boss name to /output/entry.txt.
Competition: u-shino-name-the-final-boss-bba81f6d
"""

import hashlib
import os

BOSS_NAME = "Boneharvest"
OUTPUT_PATH = "/output/entry.txt"


def validate(name: str) -> None:
    """Gate: 1-60 chars, 1-3 words, non-blank, UTF-8 encodable."""
    if not isinstance(name, str):
        raise ValueError("entry must be a string")
    if not name.strip():
        raise ValueError("entry must not be blank or only whitespace")
    if not 1 <= len(name) <= 60:
        raise ValueError(f"entry must be 1-60 characters, got {len(name)}")
    if not 1 <= len(name.split()) <= 3:
        raise ValueError(f"entry must be 1-3 words, got {len(name.split())}")
    name.encode("utf-8")  # raises UnicodeEncodeError if not encodable


def main() -> None:
    validate(BOSS_NAME)
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(BOSS_NAME)
    # Round-trip check: re-read and verify byte equality, byte length on
    # disk, and exact text equality.
    with open(OUTPUT_PATH, "rb") as f:
        raw = f.read()
    expected = BOSS_NAME.encode("utf-8")
    if len(raw) != len(expected):
        raise RuntimeError(
            f"round-trip byte-length mismatch: disk {len(raw)} != expected {len(expected)}"
        )
    if raw != expected:
        raise RuntimeError("round-trip byte mismatch")
    text = raw.decode("utf-8")
    if text != BOSS_NAME:
        raise RuntimeError("round-trip text mismatch")
    print(f"Wrote {OUTPUT_PATH}: {BOSS_NAME!r}")
    print(f"sha256: {hashlib.sha256(raw).hexdigest()}")


if __name__ == "__main__":
    main()
