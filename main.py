#!/usr/bin/env python3
"""Kitchen Perfumery: An Inspired-by Libre Recipe.

Writes one short, original DIY perfume recipe inspired by Libre's public
notes to /output/entry.txt (UTF-8, 1-800 characters). Every ingredient is
given in grams for one small bottle, with mixing and maceration steps and
one patch-test safety note. Deterministic: the same text every run.
"""

import os

ENTRY = """Kitchen Perfumery: an original Libre-inspired blend (not the proprietary formula) for one 30ml bottle, 26.2g total. Weigh everything on a 0.1g kitchen scale.
Top: mandarin 0.5g, blackcurrant 0.3g, petitgrain 0.4g.
Heart: lavender 1.0g (bridges top to heart), orange blossom 0.7g, jasmine 0.4g.
Base: vanilla 0.5g, cedar 0.3g, musk 0.4g, ambergris accord 0.2g.
Carrier: perfumer's alcohol 21.5g.
Steps: 1) Weigh base, heart, then top oils into a clean glass bottle; stir 1 minute. 2) Add alcohol, cap, shake 30 seconds. 3) Macerate 14 days in a dark cupboard, shaking daily; rest 2 days, then decant into a spray bottle.
Safety: patch-test the diluted spray on your inner elbow and wait 24 hours; never apply undiluted oils to skin, and stop if it stings."""

REQUIRED_NOTES = (
    "lavender", "mandarin", "blackcurrant", "petitgrain",
    "orange blossom", "jasmine", "musk", "vanilla", "cedar", "ambergris",
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 800, f"entry is {len(text)} chars, gate is 1-800"
    assert text.strip(), "entry must not be only whitespace"
    lowered = text.lower()
    for note in REQUIRED_NOTES:
        assert note in lowered, f"missing required note: {note}"
    assert "patch-test" in lowered, "missing patch-test safety note"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.umask(0o022)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
