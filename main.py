"""Taste of home: one line, one trick.

Writes the entry line to /output/entry.txt (MAKEFUN_OUTPUT_DIR overrides the
directory for a local run). Deterministic, standard library only.
"""

import os

LINE = (
    "Mum's tomato-egg noodles: fry the eggs first until their edges lace and "
    "crisp, then slump the tomatoes in that same browned-egg oil before the "
    "noodles go in — that pan is the whole childhood."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
