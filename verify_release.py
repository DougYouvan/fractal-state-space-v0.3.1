from __future__ import annotations

import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ALLOWLIST = ROOT / "RELEASE_FILES.txt"
MANIFEST = ROOT / "MANIFEST.sha256"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def listed_paths() -> list[str]:
    return [
        line.strip()
        for line in ALLOWLIST.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    ]


def main() -> None:
    expected_paths = listed_paths()
    if len(expected_paths) != len(set(expected_paths)):
        raise SystemExit("FAIL duplicate path in release allowlist")

    rows = []
    for line in MANIFEST.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        digest, rel = line.split("  ", 1)
        rows.append((digest, rel))
    manifest_paths = [rel for _, rel in rows]
    if manifest_paths != expected_paths:
        raise SystemExit("FAIL manifest path order/content differs from RELEASE_FILES.txt")

    bad = []
    for expected, rel in rows:
        path = ROOT / rel
        if not path.is_file():
            bad.append((rel, "MISSING"))
            continue
        actual = sha256(path)
        if actual != expected:
            bad.append((rel, "MISMATCH"))
    if bad:
        for rel, status in bad:
            print(status, rel)
        raise SystemExit(1)
    print(f"PASS {len(rows)}/{len(rows)} allowlisted release files verified")


if __name__ == "__main__":
    main()
