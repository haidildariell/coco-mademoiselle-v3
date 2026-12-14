"""Mademoiselle at the Kitchen Table II - DIY Coco Mademoiselle recipe."""

import os

HEADER = [
    "Mademoiselle at the Kitchen Table II - 10 ml spray (1 drop = 0.05 ml)",
    "You need: 10 ml glass spray bottle, dropper, kitchen funnel, 7.8 ml perfumer's alcohol or 95% vodka, fragrance/essential oils below.",
]

# Base first, then heart, then top: heaviest notes anchor the blend.
PYRAMID = [
    "1. Base first: white musk 4 drops, patchouli 3, vetiver 2, vanilla 2 (0.55 ml).",
    "2. Heart: May rose 4, jasmine 3, lychee 3 (0.50 ml).",
    "3. Top: Sicilian orange 14, bergapten-free bergamot 8 (1.10 ml).",
    "4. Twist: 1 drop pink peppercorn - the sparkle of a just-peeled orange.",
]

METHOD = [
    "5. Maya counts the drops; Jon steadies the funnel. Add the alcohol, cap, shake 30 seconds, rest 1 hour only (no long maceration), shake again.",
    "Patch-test your inner elbow 24 h; spray wrists and neck, never your face. She came for the citrus; she stayed for the musk.",
]

SECTIONS = (HEADER, PYRAMID, METHOD)


def build_entry():
    lines = []
    for section in SECTIONS:
        lines.extend(section)
    text = "\n".join(lines)
    if not 1 <= len(text) <= 800:
        raise ValueError("entry text must be 1-800 characters")
    return text


def main():
    text = build_entry()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        pass
    try:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        pass
    print(text)


if __name__ == "__main__":
    main()
