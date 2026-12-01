"""Pitch the 1 kg High-Protein Pizza (make.fun entry).

Writes one short pitch for the 1 kg high-protein pizza to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Pure stdlib; deterministic output.
"""

import os

PITCH = (
    "A full kilo of pizza, 160 grams of protein: dough made with Greek "
    "yogurt, 250g of seasoned chicken, 150g of golden mozzarella over "
    "tomato sauce. Crisp crust, proper cheese pull, one home oven, "
    "25 minutes \u2014 the pizza you crave, built like a meal that works "
    "as hard as you do."
)


def main():
    text = PITCH.strip()
    assert text, "pitch must not be empty"
    assert "\n" not in text, "pitch must be a single line"
    # House gate is 1-600 chars; this entry self-imposes a tighter 280 cap.
    assert 1 <= len(text) <= 280, f"pitch is {len(text)} chars, want 1-280"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
