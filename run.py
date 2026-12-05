import os
import runpy
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "src"
SOLUTIONS = SOURCE / "advent"


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python run.py YEAR/DAY.py")

    solution = (SOLUTIONS / sys.argv[1]).resolve()
    if not solution.is_relative_to(SOLUTIONS) or not solution.is_file():
        raise SystemExit(f"Solution not found: {sys.argv[1]}")

    sys.path.insert(0, str(SOURCE))
    os.chdir(solution.parent)
    runpy.run_path(str(solution), run_name="__main__")


if __name__ == "__main__":
    main()
