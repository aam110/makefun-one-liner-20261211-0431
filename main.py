"""One-sentence dev horror story entry.

Writes a single 161-character horror story to entry.txt in the
make.fun output directory.
"""

import os

ENTRY = (
    "Your demo runs flawlessly in rehearsal, but the second you click "
    "Present in front of forty-seven people, the screen fills with the "
    "test data you deleted in 2019."
)


def main():
    # Gate self-check: the sealed scorer only accepts 1-200 UTF-8 chars,
    # a single sentence, not only whitespace.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
