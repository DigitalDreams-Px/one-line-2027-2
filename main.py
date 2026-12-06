"""One Line, 2027 — make.fun entry.

Writes a single bold sentence predicting Bitcoin, gold or AI in 2027
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Pure standard library, deterministic, no network, no input.
"""

import os

# Third draft (final): tighten the punch — "the last people" beats
# "everyone", the em-dash gives the turn room, and naming Bitcoin in the
# punch removes the ambiguity of "it". Two hard numbers, one dated call.
ENTRY = (
    "By Christmas 2027, Bitcoin clears $250,000 and gold clears $6,000 "
    "\u2014 and the last people still calling Bitcoin a bubble are the ones "
    "who sold it at $42,000."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert text.count(".") == 1, "entry must be a single sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
