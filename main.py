"""Funniest Late Excuse entry for make.fun.

Writes one single-line excuse to entry.txt in the output directory,
after validating that it stays on one line and within the length limit.
"""

import os
from pathlib import Path

ENTRY = "I was stuck behind a dad teaching his toddler to parallel-park a shopping cart."
MAX_LENGTH = 120


def validate(text):
    """Check the entry satisfies the one-line, length-limited format."""
    if not text.strip():
        raise ValueError("Entry must not be empty.")
    if text != text.strip():
        raise ValueError("Entry must not have leading or trailing whitespace.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be exactly one line, with no line breaks.")
    if len(text) > MAX_LENGTH:
        raise ValueError(
            f"Entry is {len(text)} characters; the limit is {MAX_LENGTH}."
        )
    return text


def main():
    """Validate the entry and write it to entry.txt in the output folder."""
    text = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(text + "\n", encoding="utf-8")
    print(f"Wrote {len(text)} characters to {output_path}")


if __name__ == "__main__":
    main()
