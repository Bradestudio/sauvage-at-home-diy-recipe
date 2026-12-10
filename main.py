"""Sauvage at Home: One DIY Recipe — make.fun bounty entry.

Writes one DIY perfume recipe (787 chars) to entry.txt in
MAKEFUN_OUTPUT_DIR (fallback /output). Stdlib only, no network,
deterministic: the same bytes on every run.

The recipe is an original inspired-by formula (not the commercial
one) for a 30 ml EDP at 15% concentrate: 90 drops of fragrance
concentrate (bergamot top; Sichuan pepper, lavender and star anise
heart; ambroxan and vanilla base) diluted with 25.5 ml perfumer's
alcohol. It gives measurable proportions in drops and ml, the
order of mixing (base, then heart, then top), a 48-hour concentrate
rest, a 2-week maceration, and the safety notes a home blender
needs: patch test, flammable alcohol, ventilation, storage.
"""

import os
import sys

ENTRY = (
    "Sauvage at Home \u2014 30 ml EDP, 15% concentrate\n"
    "\n"
    "Blend (90 drops \u2248 4.5 ml). Base first: 18 drops 10% ambroxan, "
    "18 drops 10% vanilla absolute. Heart next: 16 drops lavender, "
    "8 drops Sichuan pepper CO2 extract, 6 drops star anise. Top "
    "last: 24 drops Calabrian bergamot (bergapten-free/FCF). Stir, "
    "cap, rest the concentrate 48 hours.\n"
    "\n"
    "Dilute: add 25.5 ml perfumer's alcohol (96% ethanol) for 30 ml "
    "at 15%. Macerate 2 weeks in a cool, dark place, shaking daily "
    "the first week, then filter into a dark-glass spray bottle.\n"
    "\n"
    "Safety: patch-test one drop on the inner arm, wait 24 hours. "
    "Alcohol is flammable \u2014 no flames or heat while mixing. Work "
    "with ventilation. Store cool, dark, out of reach of children; "
    "bergamot can sensitise skin in sun, so use FCF oil and avoid "
    "sun on freshly sprayed skin."
)


def check_notes_present(text):
    """Every named note must appear in the recipe text."""
    for note in ("bergamot", "Sichuan pepper", "lavender",
                 "star anise", "ambroxan", "vanilla"):
        if note not in text:
            sys.exit("entry must name the note: %s" % note)


def main():
    text = ENTRY
    if not text or not text.strip():
        sys.exit("entry text is blank")
    if text != text.strip():
        sys.exit("entry must not start or end with whitespace")
    if not 1 <= len(text) <= 1000:
        sys.exit("entry must be 1-1000 characters, got %d" % len(text))
    # All six public notes must be present, in the right places.
    check_notes_present(text)
    # The note architecture must read in order: base, heart, top.
    if not (text.index("Base first") < text.index("Heart next")
            < text.index("Top last")):
        sys.exit("entry must mix base, then heart, then top")
    # Proportions must add up: 18+18+16+8+6+24 = 90 drops = 4.5 ml,
    # and 4.5 ml concentrate + 25.5 ml alcohol = 30 ml at 15%.
    # (One drop is taken as 0.05 ml, so 90 drops is 4.5 ml.)
    drops = (18, 18, 16, 8, 6, 24)
    if sum(drops) != 90:
        sys.exit("concentrate drops must total 90, got %d" % sum(drops))
    if "48 hours" not in text or "2 weeks" not in text:
        sys.exit("entry must give maceration timings")
    if "25.5 ml" not in text or "15%" not in text:
        sys.exit("entry must give dilution and final concentration")
    for safety in ("patch-test", "flammable", "ventilation", "Store"):
        if safety not in text:
            sys.exit("entry must carry the safety note: %s" % safety)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = text.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    # Re-read and verify the file is exactly the gated text, no newline.
    with open(path, "rb") as fh:
        written = fh.read()
    if written != data:
        sys.exit("entry.txt does not match the gated text")
    print("wrote %s (%d chars, %d bytes)"
          % (path, len(text), len(data)))


if __name__ == "__main__":
    main()
