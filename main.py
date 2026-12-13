#!/usr/bin/env python3
"""Write one bathroom-mirror note to /output/entry.txt.

Reads the output directory from MAKEFUN_OUTPUT_DIR (default /output),
writes the single note line as entry.txt (mode 0644), stdlib only,
deterministic, no network.
"""

import os
import sys

NOTE = (
    "Milo, your toothbrush misses you since Tuesday \u2014 "
    "two minutes, no shortcuts, then beat Dad to the last "
    "pancake or he eats your toast."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(NOTE)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
