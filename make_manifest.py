from __future__ import annotations

import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ALLOWLIST = ROOT / "RELEASE_FILES.txt"
MANIFEST = ROOT / "MANIFEST.sha256"


def release_paths() -> list[str]:
    paths = [
        line.strip()
        for line in ALLOWLIST.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    ]
    if len(paths) != len(set(paths)):
        raise SystemExit("duplicate path in RELEASE_FILES.txt")
    for rel in paths:
        p = ROOT / rel
        if not p.is_file():
            raise SystemExit(f"missing release file: {rel}")
    return paths


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


if __name__ == "__main__":
    lines = [f"{digest(ROOT / rel)}  {rel}" for rel in release_paths()]
    MANIFEST.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {len(lines)} manifest entries")
