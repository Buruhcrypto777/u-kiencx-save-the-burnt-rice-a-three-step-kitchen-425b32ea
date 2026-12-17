#!/usr/bin/env python3
"""Rescue the good rice sitting above a scorched pot bottom.

Why the rescue is ordered this way
----------------------------------
The damage in a burnt pot is local: the grains touching the base are
black and bitter, while the layer above them is often perfectly fine.
The danger is mixing. One stir drags char and smoke through rice that
was still clean, so separation has to come before everything else.
Spooning only the pale top into another bowl, and deliberately
abandoning both the crust and a thin buffer layer just over it, keeps
stray dark flecks out even when the burnt line is ragged.

What remains after that is mostly a smell problem, not a cooking
problem. The rescued rice is already tender, so adding water or
re-steaming would only make it soggy. A slice of plain white bread
resting on the hot grains under a lid works differently: its soft,
porous crumb catches the steamy air that carries the burnt odour, and
when the bread is thrown away the smell goes with it. Five to ten
minutes is long enough for that exchange without letting the rice go
cold.

Finishing is about texture. A fork lifts and separates grains where a
spoon would press them together, and leaving extra water out protects
the fluffiness the first two steps preserved. A quick taste at the end
is the honest check that the rescue actually worked before serving.

What this program does
----------------------
It assembles the three steps into one line, checks the result against
the entry rules (exactly three numbered steps, a single line, between
1 and 280 characters), writes it without a trailing newline to
``entry.txt`` in the folder named by ``OUTPUT_DIR`` (the current folder
when that variable is unset, created if missing), and prints the same
line. Only the standard library is used, and every run writes exactly
the same bytes, so running it twice is harmless.
"""

import os
from pathlib import Path

# Each step is kept apart so the three-step shape is visible in the code
# and can be checked before the steps are joined into the final line.
STEPS = (
    "1. Don't stir or scrape. Off the heat, spoon the clean top layer "
    "into a fresh bowl, leaving the burnt base and a thin layer above it.",
    "2. Lay white bread on the hot rice, cover 5-10 min to absorb "
    "the burnt smell, then discard it.",
    "3. Fluff with a fork, add no water, taste, serve.",
)

ENTRY = " ".join(STEPS)

MAX_LENGTH = 280


def validate_entry(text: str) -> None:
    """Reject anything that is not one line of three numbered steps."""
    if not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if not 1 <= len(text) <= MAX_LENGTH:
        raise ValueError(
            f"entry must be 1-{MAX_LENGTH} characters, got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    markers = [text.find(f"{number}. ") for number in (1, 2, 3)]
    if markers[0] != 0 or -1 in markers or markers != sorted(markers):
        raise ValueError("entry must hold steps 1, 2 and 3 in order")
    if " 4. " in text:
        raise ValueError("entry must hold exactly three steps, not four")


def write_entry() -> Path:
    """Validate the entry, save it under OUTPUT_DIR, and return its path."""
    validate_entry(ENTRY)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "."))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    return entry_path


def main() -> None:
    """Write the entry file and echo the same line to the terminal."""
    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()
