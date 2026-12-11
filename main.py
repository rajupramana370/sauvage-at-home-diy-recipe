#!/usr/bin/env python3
"""Sauvage at Home: one original inspired-by DIY recipe.

Writes a 1-1000 character UTF-8 recipe to /output/entry.txt,
falling back to ./output/entry.txt when /output is unwritable.
Stdlib only, no network.
"""

import os
import sys

# Formula arithmetic (ml): 30 ml at 18% EDP.
TOTAL_ML = 30.0
CONCENTRATION = 0.18
CONCENTRATE_ML = 5.4
ALCOHOL_ML = 24.6
PARTS_ML = {
    "ambroxan 10% in DPG": 2.4,
    "Calabrian bergamot FCF oil": 1.5,
    "lavender oil": 0.9,
    "Sichuan pepper oil": 0.3,
    "vanilla absolute 10%": 0.18,
    "star anise oil": 0.12,
}

RECIPE = """Sauvage at Home (inspired-by DIY, not commercial). 30 ml EDP at 18%: 5.4 ml concentrate + 24.6 ml perfumer's alcohol (96% ethanol).
Top: bright bergamot. Heart: peppered lavender. Base: dry ambroxan, trace vanilla.
Concentrate: ambroxan 10% in DPG 2.4 ml (base, mineral-woody); Calabrian bergamot FCF oil 1.5 ml (top); lavender oil 0.9 ml (heart); Sichuan pepper oil 0.3 ml (heart); vanilla absolute 10% 0.18 ml (base); star anise oil 0.12 ml (heart). Total 5.4 ml.
Method: clean glass - ambroxan+vanilla first, then lavender, pepper, anise, bergamot last. Cap, rest 7 days dark, shake daily; add alcohol, rest 14 days more. Optional chill 24 h + paper-filter. Label/date.
Balance: bergamot flashes first; pepper keeps lavender dry, anise bridges to ambroxan, vanilla rounds edges.
Safety: FCF bergamot only; patch test inner elbow, wait 24 h, stop if irritation. Alcohol flammable - no flame/sparks; ventilate, gloves/eye care. Store cool, dark, upright, away from children."""

REQUIRED = [
    "bergamot", "Sichuan pepper", "lavender", "star anise",
    "ambroxan", "vanilla", "18%", "24.6 ml", "7 days", "14 days",
    "patch test", "flammable", "ventilate", "Store cool",
]


def validate(text: str) -> None:
    if not (1 <= len(text) <= 1000):
        raise ValueError(f"recipe length {len(text)} outside 1-1000")
    if not text.strip():
        raise ValueError("recipe is only whitespace")
    missing = [k for k in REQUIRED if k not in text]
    if missing:
        raise ValueError(f"missing required terms: {missing}")
    for name, ml in PARTS_ML.items():
        if f"{name} {ml:g} ml" not in text:
            raise ValueError(f"proportion for {name} missing from recipe")
    if abs(sum(PARTS_ML.values()) - CONCENTRATE_ML) > 1e-9:
        raise ValueError("concentrate parts do not sum to 5.4 ml")
    if abs(CONCENTRATE_ML + ALCOHOL_ML - TOTAL_ML) > 1e-9:
        raise ValueError("concentrate + alcohol != 30 ml")
    if abs(CONCENTRATE_ML / TOTAL_ML - CONCENTRATION) > 1e-9:
        raise ValueError("concentration is not 18%")


def write_entry(text: str) -> str:
    data = text.encode("utf-8")
    for path in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            with open(path, "wb") as fh:
                fh.write(data)
            with open(path, "rb") as fh:
                if fh.read() != data:
                    raise OSError(f"byte verification failed for {path}")
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main() -> int:
    validate(RECIPE)
    path = write_entry(RECIPE)
    print(f"wrote {len(RECIPE)} characters to {path}")
    print(RECIPE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
