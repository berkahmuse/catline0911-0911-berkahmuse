"""Bottle Caps in the Sink - a one-line cat portrait.

The whole submission is a single sentence about Suki, her bent ear,
and the nightly applause she demands from the bathroom sink.
"""

import os
from pathlib import Path

ENTRY = (
    "Suki is a tiny black cat with a bent ear who carries bottle caps "
    "to the bathroom at 3 a.m., drops each in the sink, and yells "
    "until someone applauds."
)


def check(text: str) -> str:
    """Validate the gate rules and return the line exactly as written.

    Length, line breaks, and padding are all checked before anything
    touches disk, so a bad edit fails loudly instead of shipping.
    """
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry length {len(text)} outside 1-200")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must not contain a line break")
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    return text


def main() -> None:
    line = check(ENTRY)
    target_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    out_file = target_dir / "entry.txt"
    out_file.write_text(line + "\n", encoding="utf-8")
    print(f"wrote {len(line)} chars to {out_file}")


if __name__ == "__main__":
    main()
