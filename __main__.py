from __future__ import annotations

import argparse
import json
from pathlib import Path

from .order3_theorem import write_results as write_order3
from .order4_novelty import write_order4_results


def main() -> None:
    parser = argparse.ArgumentParser(description="Reproduce the fractal-state-space theorem certificates.")
    parser.add_argument("--output", type=Path, default=Path("results"))
    parser.add_argument("--order3-only", action="store_true")
    parser.add_argument("--order4-only", action="store_true")
    args = parser.parse_args()
    if args.order3_only and args.order4_only:
        parser.error("choose at most one of --order3-only and --order4-only")
    if not args.order4_only:
        s3 = write_order3(args.output)
        print(json.dumps({"order3": s3}, indent=2, sort_keys=True))
    if not args.order3_only:
        s4 = write_order4_results(args.output)
        print(json.dumps({"order4_breakdown": s4["breakdown"]}, indent=2, sort_keys=True))
        print("order4_transient:", s4["transient"]["theorem"])


if __name__ == "__main__":
    main()
