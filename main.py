#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza.

A deterministic, stdlib-only entry for make.fun's
u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0 bounty.

The program writes one short pitch for a 1 kg high-protein pizza to
/output/entry.txt.  The gate requires UTF-8 text of 1 to 600 characters,
not only whitespace, so the pitch is validated before it is written.

Recipe maths behind the pitch (kept believable, per the judge brief):
  - 200 g Greek yogurt (0% fat, ~10 g protein / 100 g)  -> ~20 g protein
  - 200 g self-raising flour (~9 g protein / 100 g)     -> ~18 g protein
  - 150 g tomato passata (~1 g protein / 100 g)         -> ~2 g protein
  - 150 g part-skim mozzarella (~24 g protein / 100 g)  -> ~36 g protein
  - 150 g cooked chicken breast (~31 g protein / 100 g) -> ~46 g protein
  - mushrooms + spinach, about 100 g                    -> ~2 g protein
  Total: ~960 g of food (about a kilo once baked down with a drizzle
  of olive oil) carrying ~124 g of protein, about 30 g per slice,
  roughly 1,600 calories for the whole pizza.
"""

import os

PITCH = (
    "One kilo of pizza. Over 120 grams of protein. Still pizza night, "
    "not a punishment. The base is 200 g Greek yogurt folded into 200 g "
    "self-raising flour — soft inside, crisp at the edges, no kneading "
    "marathon. Then 150 g tomato passata, 150 g part-skim mozzarella, and "
    "150 g shredded chicken breast, with mushrooms and spinach on top. "
    "That is about 124 g of protein in the whole kilo, around 30 g a slice, "
    "for roughly 1,600 calories. Twenty minutes in a home oven at 220\u00b0C and "
    "it comes out bubbling and golden. One pan, four slices, genuinely "
    "filling \u2014 bake the whole kilo tonight."
)

MIN_CHARS = 1
MAX_CHARS = 600


def build_pitch() -> str:
    """Return the pitch, validated against the gate's length rules."""
    text = PITCH.strip()
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "pitch must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text:
        raise ValueError("pitch must not be only whitespace")
    return text


def main() -> None:
    text = build_pitch()
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print("wrote %s (%d characters)" % (out_path, len(text)))


if __name__ == "__main__":
    main()
