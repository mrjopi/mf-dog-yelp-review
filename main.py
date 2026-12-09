#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review -- entry program.

Writes one dog-written Yelp review (a single line, stars and all)
to /output/entry.txt.
"""
import os

ENTRY = "The sliding door at Petco opened before I even barked, so I strolled in like I owned the place. 5 stars. Then it opened for a poodle in a sweater. 4 stars. No standards."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
