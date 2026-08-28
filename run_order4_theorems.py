from __future__ import annotations

import json
from pathlib import Path

from fractal_state_space.order4_novelty import write_order4_results


def main() -> None:
    summary = write_order4_results(Path("results"))
    print(json.dumps(summary["breakdown"], indent=2, sort_keys=True))
    print("transient_formula:", summary["transient"]["theorem"])


if __name__ == "__main__":
    main()
