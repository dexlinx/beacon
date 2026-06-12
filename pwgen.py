#!/usr/bin/env python3
"""
pwgen.py — Quick Password Generator
part of beacon
"""

import random

WORDS = [
    # Star Wars
    "vader", "luke", "leia", "yoda", "r2d2", "c3po", "chewie", "falcon",
    "jedi", "sith", "force", "obiwan", "anakin", "padme", "jabba", "ewok",
    "deathstar", "tatooine", "endor", "hoth", "dagobah", "mandalore",
    "grogu", "mando", "palpatine", "maul", "grievous", "boba", "fett",
    # Zelda
    "link", "zelda", "ganon", "triforce", "hyrule", "navi", "epona",
    "kokiri", "goron", "zora", "sheikah", "deku", "majora", "midna",
    "farore", "nayru", "din", "impa", "saria", "ruto", "darunia",
    "kakariko", "gerudo", "koroks", "bokoblin", "lynel", "guardian",
]

SUFFIXES = ["123", "1", "!", "99", "2024", "#1", "00", "1234"]

def generate():
    word = random.choice(WORDS)
    suffix = random.choice(SUFFIXES)
    # 50% chance to capitalize first letter
    if random.random() > 0.5:
        word = word.capitalize()
    return word + suffix

if __name__ == "__main__":
    print("
  beacon / pwgen — Password Generator")
    print("  " + "-" * 34)
    count = 8
    print(f"  Generating {count} passwords...
")
    for i in range(count):
        print(f"  {generate()}")
    print("
  Pick one and stay safe out there.
")
