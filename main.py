"""Proud Little Baker: one picture for make.fun's robot-baker bounty.

The picture ships in this repository as robot.jpg (1024x1024 JPEG).
This program writes those exact bytes to entry.png in the output
directory the grader hands it (MAKEFUN_OUTPUT_DIR, else /output),
so every run produces the same file, byte for byte.
"""

import os
import sys


def picture_bytes():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "robot.jpg"), "rb") as handle:
        return handle.read()


def main():
    data = picture_bytes()
    # The gate takes a whole PNG or JPEG of at most 1 MiB; refuse to
    # write anything else rather than hand the judge a broken file.
    if not data.startswith(b"\xff\xd8") or not data.endswith(b"\xff\xd9"):
        raise ValueError("robot.jpg is not a complete JPEG")
    if len(data) > 1024 * 1024:
        raise ValueError("robot.jpg is over the 1 MiB gate limit")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.png"), "wb") as handle:
        handle.write(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
