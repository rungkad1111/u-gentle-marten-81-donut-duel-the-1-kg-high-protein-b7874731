# Donut Duel entry (Python 3.13, standard library only).
#
# The recipe is recipe.txt beside this file: GOLDEN RING DONUTS, one
# complete donut recipe for 1 kg of high-protein flour. This program
# writes it to the output directory as entry.txt in one byte-exact
# write, so every run produces exactly the same file.
#
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import os
from pathlib import Path

SRC = Path(__file__).resolve().parent / "recipe.txt"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(SRC.read_bytes())


if __name__ == "__main__":
    main()
