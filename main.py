#!/usr/bin/env python3
"""Write a one-line recipe for a perfect grilled cheese.

The bounty wants exactly one sentence, 200 characters or
fewer, that a stranger could cook from: the bread, the
cheese or blend, the fat on the crust, low and slow heat
with timing, and one trick that makes it memorable. No
title, no list, no explanation after it.

This recipe's choices are deliberate, and the revision
leaves nothing to guess: two sourdough slices, which
hold up to a long griddle, and a weighed 80g of cheese
so the pile is neither skimpy nor sliding out.
Mayonnaise outside, edge to edge, browns more evenly
than butter and never leaves a pale corner; inside,
grated sharp cheddar brings the flavour and Gruyere
the pull, over Dijon so no bite is bread alone. Four
low minutes a side crisps without scorching, a lid
for the first two steams the centre molten — the one
trick worth remembering — and a short rest lets the
cheese set just enough to cut diagonally and still pull.
"""

import os
from pathlib import Path

# Three beats, kept apart so each required element stays
# legible: the fat and bread, the cheese, and the heat
# with the trick. Joined, they must stay one sentence
# inside the 200-character gate, with room to spare.
CRUST = "Spread mayo outside two sourdough slices edge to edge,"
CHEESE = (
    "pile 80g grated sharp cheddar and Gruyere "
    "over Dijon inside,"
)
HEAT_AND_TRICK = (
    "griddle low and slow 4 minutes a side, lid on first 2, "
    "rest 1, cut diagonally."
)
MAX_CHARS = 200


def build_entry() -> str:
    """Assemble the recipe and check it against the gate.

    Checking here means a later edit that pads the line,
    splits it in two, wraps it in quotation marks, or
    drops the bread, cheese, fat, heat or trick fails
    loudly at build time instead of reaching the judge
    off-form.
    """
    entry = f"{CRUST} {CHEESE} {HEAT_AND_TRICK}"
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, cap {MAX_CHARS}")
    if "\n" in entry or entry != entry.strip():
        raise ValueError("the entry must be one clean line")
    if entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("the entry must be exactly one sentence")
    if entry.startswith(('"', "'")) and entry.endswith(('"', "'")):
        raise ValueError("no quotation marks around the whole line")
    for anchor in (
        "mayo outside",
        "two sourdough slices",
        "edge to edge",
        "80g grated sharp cheddar",
        "Gruyere",
        "Dijon inside",
        "low and slow",
        "4 minutes a side",
        "lid on first 2",
        "rest 1",
    ):
        if anchor not in entry:
            raise ValueError(f"the recipe lost its anchor: {anchor}")
    if not entry.endswith("cut diagonally."):
        raise ValueError("the diagonal cut must land last")
    return entry


def output_path() -> Path:
    """Where the graded text belongs, honouring a local override."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    text = build_entry() + "\n"
    path = output_path()
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    except OSError:
        # A home machine may refuse to create /output; the
        # graded sandbox provides it, so this only helps
        # local runs.
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(text, encoding="utf-8")
    print(text, end="")


if __name__ == "__main__":
    main()
