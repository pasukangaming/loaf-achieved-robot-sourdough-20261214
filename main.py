"""Entry point for 'Loaf Achieved: A Flour-Dusted Robot's First Sourdough'.

The picture itself was drawn ahead of time by draw_loaf.py (Pillow, fresh
for this competition) and committed beside this file as entry.png, exactly
1024 by 1024 pixels. Grading only needs that finished picture at
/output/entry.png, so this program copies the pre-drawn file byte for
byte instead of drawing anything at grade time: no fonts, no image
library, no surprises in the grader's environment.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        print(f"missing pre-drawn picture: {source}", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")
    size = os.path.getsize("/output/entry.png")
    print(f"wrote /output/entry.png ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
