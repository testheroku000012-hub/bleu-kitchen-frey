#!/usr/bin/env python3
"""Kitchen Perfumery: inspired-by Bleu de Chanel recipe (cold-crash finish).

Writes one short recipe (<=800 chars) to /output/entry.txt.
Stdlib only, deterministic.
"""
import os

# Gram weights, all measurable on a 0.1 g kitchen scale.
BASE = {"cedarwood": 1.2, "sandalwood": 1.0, "incense": 0.5}   # 2.7 g anchor
HEART = {"grapefruit": 1.2, "ginger": 0.6}                     # 1.8 g heart
TOP = {"lemon": 1.2, "mint": 0.3}                              # 1.5 g top
ALCOHOL_G = 24.0                                               # perfumer's alcohol

OILS_G = round(sum(BASE.values()) + sum(HEART.values()) + sum(TOP.values()), 1)
TOTAL_G = round(OILS_G + ALCOHOL_G, 1)

ENTRY = (
    "Bleu kitchen perfume, 30.0g total (20% oils). Weigh on a 0.1g scale: "
    "cedarwood 1.2g, sandalwood 1.0g, incense 0.5g, grapefruit 1.2g, "
    "ginger 0.6g, lemon 1.2g, mint 0.3g; perfumer's alcohol 24.0g. "
    "Oils total 6.0g: woody base 2.7g, grapefruit-ginger heart 1.8g, "
    "lemon-mint top 1.5g.\n"
    "1) Put the base oils in a clean glass jar, swirl 1 minute. "
    "2) Add heart, then top, swirling after each. "
    "3) Pour in the alcohol, cap, shake 30 seconds. "
    "4) Label and date the jar; macerate 14 days in a dark cupboard, "
    "shaking 10 seconds daily the first week. "
    "5) Cold-crash: fridge 48 hours, then pour slowly through a coffee "
    "filter into a spray bottle; rest 2 days before wearing.\n"
    "Patch test: one spray on the inner elbow, wait 24 hours; skip wider "
    "use if it itches or reddens, and keep away from eyes and flame."
)


def validate(text: str) -> None:
    assert OILS_G == 6.0, OILS_G
    assert TOTAL_G == 30.0, TOTAL_G
    assert round(OILS_G / TOTAL_G, 2) == 0.20
    assert round(sum(BASE.values()), 1) == 2.7
    assert round(sum(HEART.values()), 1) == 1.8
    assert round(sum(TOP.values()), 1) == 1.5
    for note in ("lemon", "grapefruit", "mint", "ginger",
                 "cedarwood", "sandalwood", "incense"):
        assert note in text, note
    assert "Patch test" in text
    assert 1 <= len(text) <= 800, len(text)
    text.encode("utf-8").decode("utf-8")


def main() -> None:
    validate(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)
    print(f"[{len(ENTRY)} chars -> {path}]")


if __name__ == "__main__":
    main()
