"""Build the distributable ZIP from RELEASE_FILES.txt plus MANIFEST.sha256 only."""
from __future__ import annotations

import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ALLOWLIST = ROOT / "RELEASE_FILES.txt"
MANIFEST = ROOT / "MANIFEST.sha256"
ARCHIVE_ROOT = "fractal-state-space-v0.3.1"


def listed_paths() -> list[str]:
    paths = [
        line.strip()
        for line in ALLOWLIST.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    ]
    if len(paths) != len(set(paths)):
        raise SystemExit("duplicate path in RELEASE_FILES.txt")
    for rel in paths:
        if not (ROOT / rel).is_file():
            raise SystemExit(f"missing release file: {rel}")
    return paths


def main() -> None:
    if not MANIFEST.is_file():
        raise SystemExit("MANIFEST.sha256 is missing; run make_manifest.py first")
    out = ROOT.parent / f"{ARCHIVE_ROOT}.zip"
    paths = listed_paths() + ["MANIFEST.sha256"]
    with zipfile.ZipFile(out, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for rel in paths:
            zf.write(ROOT / rel, f"{ARCHIVE_ROOT}/{rel}")
    with zipfile.ZipFile(out) as zf:
        names = zf.namelist()
    expected = [f"{ARCHIVE_ROOT}/{rel}" for rel in paths]
    if names != expected:
        raise SystemExit("archive member list differs from allowlist + manifest")
    print(f"wrote {out}")
    print(f"PASS {len(names)} archive members exactly match allowlist + manifest")


if __name__ == "__main__":
    main()
