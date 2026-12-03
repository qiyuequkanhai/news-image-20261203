#!/usr/bin/env python3
"""Entry point for 'The World Today - Thursday 3 December 2026'.

Runs the front-page builder (tools/build_image.py) and writes the resulting
entry.png into the directory named by the MAKEFUN_OUTPUT_DIR environment
variable. Pure standard library. Nothing is written into this repository.
"""

import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
BUILDER = os.path.join(HERE, "tools", "build_image.py")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        tmp_png = os.path.join(tmp, "entry.png")
        result = subprocess.run(
            [sys.executable, BUILDER, tmp_png],
            check=False,
        )
        if result.returncode != 0:
            return result.returncode
        shutil.copyfile(tmp_png, os.path.join(out_dir, "entry.png"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
