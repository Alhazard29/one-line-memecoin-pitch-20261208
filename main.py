#!/usr/bin/env python3
"""One-Line Memecoin Pitch entry.

Writes one text to /output/entry.txt: the invented memecoin $TYPING and its
one-sentence pitch, delivered with a completely straight face.
"""

import os

TEXT = "$TYPING: backed 1:1 by the three dots your ex leaves on screen for 47 minutes before replying 'k'."


def main():
    # Gate: the entry must be 1-160 UTF-8 characters, not only whitespace.
    if not (1 <= len(TEXT) <= 160) or not TEXT.strip():
        raise SystemExit("entry text fails the 1-160 char gate: %d chars" % len(TEXT))
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
