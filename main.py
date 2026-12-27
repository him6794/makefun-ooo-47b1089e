#!/usr/bin/env python3
"""Write the out-of-office one-liner to /output/entry.txt."""
import os

PARTS = [
    "Happy New Year \u2014 I'm off until January 2nd, so your email will be ",
    "answered by my inbox, which is also on holiday.",
]


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    text = "".join(PARTS)
    # Gate: one sentence, 1-280 characters, non-whitespace, trailing LF only.
    # The joke lands in the first line, so keep it tight and single-sentence.
    assert 1 <= len(text) <= 280 and text.strip(), "entry out of gate"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
