"""Write this entry's one-line excuse to the output directory."""

import os
from pathlib import Path

ENTRY = "I was stuck behind a dad teaching his toddler to parallel-park a shopping cart."


def main() -> None:
    if len(ENTRY) > 120 or "\n" in ENTRY:
        raise ValueError("entry must be one line of at most 120 characters")
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
