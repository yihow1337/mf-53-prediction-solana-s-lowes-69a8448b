#!/usr/bin/env python3
"""Write the competition artifact: one line, one exact SOL price call.

The call lives in entry.txt beside this script, so there is a single source of
truth. Output is byte-identical on every run: fixed text, fixed encoding,
fixed newline, no clock and no network.
"""

import os
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
GATE_MAX_CHARS = 180


def read_entry() -> str:
    text = (HERE / "entry.txt").read_text(encoding="utf-8").strip()
    if not text or len(text) > GATE_MAX_CHARS:
        raise SystemExit(f"entry.txt fails the gate: {len(text)} characters")
    return text


def main() -> None:
    entry = read_entry()
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    with open(out_dir / "entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
