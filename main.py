#!/usr/bin/env python3
"""Write a single-line entry to /output/entry.txt.

The entry is validated before writing (non-empty, no surrounding
whitespace, no control characters, single line, at most 280 chars) and
verified by reading the file back afterwards, so a silent partial or
corrupted write cannot pass unnoticed. An optional positional argument
overrides the output path for local testing.
"""

import sys
from pathlib import Path

ENTRY = (
    "I left it at 'works on my machine' because my machine is the only one "
    "that has agreed to testify, and its lawyer advises against further "
    "documentation."
)
DEFAULT_OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 280


def validate(text: str) -> None:
    """Raise ValueError unless *text* is a clean single line within limit."""
    if not text:
        raise ValueError("entry must not be empty")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        raise ValueError("entry must be a single line without control characters")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")


def write_entry(output: Path) -> None:
    validate(ENTRY)
    output.parent.mkdir(parents=True, exist_ok=True)
    payload = (ENTRY + "\n").encode("utf-8")
    output.write_bytes(payload)
    # Read back and compare bytes so encoding/truncation issues surface.
    if output.read_bytes() != payload:
        raise OSError(f"verification failed: {output} does not match entry")


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) > 1:
        print("usage: main.py [output_path]", file=sys.stderr)
        return 2
    output = Path(args[0]) if args else DEFAULT_OUTPUT
    try:
        write_entry(output)
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"Wrote {len(ENTRY)} chars to {output}")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
