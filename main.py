"""Wallet Horoscopes for Next Week (u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969).

Writes one 103-character horoscope line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Python 3.13, standard library only.
The text is fixed, so repeated runs are byte-identical.
"""
import os

ENTRY = (
    "Next week, the dust you sold Monday triples by Friday; "
    "you'll buy it back Sunday, at the top, with gas."
)


def main():
    # Gate: 1-140 characters, not only whitespace, a single line,
    # and at most 20 words.
    assert 1 <= len(ENTRY) <= 140 and ENTRY.strip() and "\n" not in ENTRY
    assert len(ENTRY.split()) <= 20
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read-back verification: the file on disk must be exactly the entry.
    with open(os.path.join(out_dir, "entry.txt"), "r", encoding="utf-8") as f:
        assert f.read() == ENTRY, "entry.txt read-back mismatch"


if __name__ == "__main__":
    main()
