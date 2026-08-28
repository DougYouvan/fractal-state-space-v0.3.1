from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from fractal_state_space.order3_theorem import write_results

if __name__ == "__main__":
    summary = write_results(ROOT / "results")
    for key, value in summary.items():
        print(f"{key}: {value}")
