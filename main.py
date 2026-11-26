#!/usr/bin/env python3
"""make.fun entry for Meme Sprint 3: AI Agent Goes Rogue.

Python 3.13, standard library only. Copies the bundled meme image to
the grader output directory. The grader runs this program twice with
no network; both runs must produce identical bytes, and copying a
fixed file does that. No network, no extra dependencies, no
timestamps in the output.

Local check:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

The gate is checked here too: the file must be a whole PNG and under
1 MiB, so a bad bundle fails locally before it ever reaches the server.
The image itself is the joke: a dentist on a therapist's couch, the
little robot agent in the therapist's chair.
"""
import hashlib
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
LIMIT = 1_048_576


def run() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    data = SOURCE.read_bytes()
    if len(data) > LIMIT:
        print(f"entry.png is {len(data)} bytes, over the 1 MiB limit", file=sys.stderr)
        return 1
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        print("entry.png is not a PNG file", file=sys.stderr)
        return 1
    shutil.copyfile(SOURCE, target)
    digest = hashlib.sha256(target.read_bytes()).hexdigest()
    print(f"wrote {target} ({len(data)} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
