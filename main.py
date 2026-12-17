#!/usr/bin/env python3
"""Save the Burnt Rice: A Three-Step Kitchen Rescue.

A tiny, dependency-free entry generator for a make.fun bounty that asks
for exactly three short, practical steps to rescue the edible top layer
of rice from a pot whose bottom has scorched.

Kitchen reasoning behind the wording
------------------------------------
1. Isolation before anything else. Stirring or scraping is the fastest
   way to fold bitter, blackened grains and their smoky flavour through
   the whole pot, so the first move is to take the pot off the heat and
   lift only the clean upper layer into a fresh bowl. Deliberately
   leaving the burnt base behind, plus a thin sacrificial layer of rice
   just above it, keeps charred fragments out of the rescued portion
   even where the scorch line is uneven.
2. Odour absorption without wetting the grains. A slice of plain white
   bread laid directly on the hot rice under a cover is a classic
   rescue trick: the porous crumb traps steam carrying the burnt smell
   while the rice rests for five to ten minutes. The bread is then
   thrown away, taking much of that odour with it. Unlike rinsing,
   re-steaming with extra liquid, or stirring in sauces, this adds no
   water, so the grains stay separate instead of turning mushy.
3. Gentle finishing. Fluffing with a fork rather than pressing with a
   spoon separates the grains and lets any last trapped steam escape
   without crushing them. The explicit "add no water" guards the
   texture at the exact moment a cook might be tempted to re-wet the
   rice, and tasting before serving confirms the rescue worked.

Output contract
---------------
The entry is a single line of exactly three numbered steps and must fit
the strict 1-280 character gate. Running this script writes that text,
with no trailing newline, to ``entry.txt`` inside the directory named
by the ``OUTPUT_DIR`` environment variable (falling back to the current
working directory when the variable is unset), creating the directory
if needed, and also prints the entry to standard output. The script is
pure standard library, deterministic, and safe to run repeatedly: every
run produces byte-identical output.
"""

import os
from pathlib import Path

ENTRY = (
    "1. Don't stir or scrape. Off the heat, spoon the clean top layer "
    "into a fresh bowl, leaving the burnt base and a thin layer above "
    "it. 2. Lay white bread on the hot rice, cover 5-10 min to absorb "
    "the burnt smell, then discard it. 3. Fluff with a fork, add no "
    "water, taste, serve."
)


def main() -> None:
    """Validate the entry, write it to $OUTPUT_DIR/entry.txt, and print it."""
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(ENTRY)}")

    output_dir = Path(os.environ.get("OUTPUT_DIR", "."))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
