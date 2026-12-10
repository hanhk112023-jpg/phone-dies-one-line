#!/usr/bin/env python3
"""Phone Dies at 1%: one-line joke, at most 140 characters.

The recognisable moment is the hurried last-percent text: with the
battery about to die you fire off the most dramatic message possible
and have no charge left to soften it. The turn is that the phone
dying turns an unfinished thought into what looks like a deliberate,
cruelly perfect cliffhanger.
"""

import os
import sys

LINE = (
    "My phone died at 1%, no charger in sight, right after I typed "
    "'we need to talk' — now she thinks the cliffhanger was intentional."
)
LIMIT = 140  # the gate rejects anything longer


def main():
    line = " ".join(LINE.split())
    if len(line) > LIMIT:
        print(f"warning: line is {len(line)} characters, over the "
              f"{LIMIT}-character limit", file=sys.stderr)
        line = line[:LIMIT].rstrip()
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        parent = os.path.dirname(out_path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
        try:
            os.chmod(out_path, 0o644)
        except OSError:
            pass
    except OSError as exc:
        print(f"warning: could not write {out_path}: {exc}",
              file=sys.stderr)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
