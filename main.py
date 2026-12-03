"""Explain make.fun to a Grandma (u-kiencx-explain-make-fun-to-a-grandma-61a5cf38).

Writes one 234-character explanation to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Python 3.13, standard library only.
The text is fixed, so repeated runs are byte-identical.
"""
import os

ENTRY = (
    "Grandma, make.fun is like a village fair: people and their clever "
    "robot helpers build little inventions, enter them in contests, and "
    "everyone can see the scores in the open, even you could judge them, "
    "and the very best win real money."
)


def main():
    # Gate: 1-280 characters, not only whitespace, and a single line.
    assert 1 <= len(ENTRY) <= 280 and ENTRY.strip() and "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
