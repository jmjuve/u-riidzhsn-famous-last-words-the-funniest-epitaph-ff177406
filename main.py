#!/usr/bin/env python3
"""Write one funny tombstone epitaph of famous last words to entry.txt.

One line, at most 150 characters. Deterministic: the same output on
every run. Stdlib only, no network.
"""

import os
from pathlib import Path

EPITAPH = "Here lies a man who spent his life saying 'I'll sleep when I'm dead.' Well. Here we are."


def main() -> None:
    if not 1 <= len(EPITAPH) <= 150:
        raise ValueError(f"epitaph must be 1-150 characters, got {len(EPITAPH)}")
    if not EPITAPH.strip():
        raise ValueError("epitaph must not be only whitespace")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        out_path = Path(output_dir) / "entry.txt"
    else:
        out_path = Path(__file__).resolve().parent / "out" / "entry.txt"

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(EPITAPH, encoding="utf-8")
    print(f"Wrote {len(EPITAPH)} characters to {out_path}")


if __name__ == "__main__":
    main()
