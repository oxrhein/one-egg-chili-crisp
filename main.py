#!/usr/bin/env python3
"""Chili-Crisp Lace Egg.

One egg, one spoon of chili crisp: fry until the edges lace and
crackle, slide it over hot rice, break the yolk over everything.
Four minutes, one pan, breakfast upgraded past recognition.

Standard library only; writes entry.txt to $MAKEFUN_OUTPUT_DIR
(default /output).
"""
import os

ENTRY = (
    "Fry one egg in a spoon of chili crisp until the edges lace and "
    "crackle, slide it over hot rice, break the runny yolk over "
    "everything: four minutes, one pan, breakfast upgraded."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    assert 1 <= len(ENTRY) < 180, len(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
