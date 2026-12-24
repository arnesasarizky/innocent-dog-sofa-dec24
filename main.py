#!/usr/bin/env python3
"""Innocent Dog: copy the bundled entry image to the output directory.

The entry is one original 1024x1024 image of a golden retriever sitting
proudly amidst exploded sofa cushion fluff, pretending nothing happened.
This program is deterministic: it copies entry.png byte-for-byte to
$MAKEFUN_OUTPUT_DIR/entry.png (or /output/entry.png when unset).
"""

import os
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    data = source.read_bytes()
    # Gate guard: whole PNG, at most 1 MiB. Fail loudly rather than
    # writing an invalid entry.
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise SystemExit("entry.png is not a PNG")
    if len(data) > 1_048_576:
        raise SystemExit("entry.png exceeds 1 MiB gate")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.png").write_bytes(data)


if __name__ == "__main__":
    main()
