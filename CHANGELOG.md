# Changelog

## 0.3.1 — 2026-08-27

- Replaced historical-sounding "first breakdown" wording with the mathematically proved **minimum-order breakdown** at grid order `N=4`.
- Strengthened GitHub Actions integrity testing: CI now regenerates theorem outputs and verifies them immediately against the **committed** `MANIFEST.sha256`.
- Removed `make_manifest.py` from ordinary CI; manifest creation remains an explicit maintainer/release-construction operation.
- No mathematical theorem, dataset, or proof logic changed from v0.3.0.


## 0.3.1 — 2026-08-27

- Added **Theorem A (exponential finite-stage homology with zero bonding maps)** for explicit order-4 mask `5079`:
  - the limiting fractal is a dendrite;
  - `H_1(K^(n); Z) ~= Z^(9^(n-1))` for every `n >= 1`;
  - exact cubical formulas `F_n=9^n`, `E_n=3*9^n+1`, `V_n=17*9^(n-1)+2`;
  - every inclusion-induced map `H_1(K^(n+1))->H_1(K^(n))` is zero.
- Added a structural proof using a nine-copy cover whose eight finite-level intersections are single contractible edges and whose nerve is a tree.
- Added **Theorem B (order-4 sharpness against level 2)**:
  - explicit order-4 mask `4797` has `beta1(K1)=beta1(K2)=0`, `beta1(K3)=2`, while the limit has nontrivial fundamental group;
  - therefore the general level-3 sufficient bound cannot be replaced by level 2.
- Exhaustively classified the complete connected proper order-4 universe:
  - 10,877 raw states / 1,439 D4 classes;
  - 376 raw / 49 D4 classes break the order-3 level-2 equivalence;
  - 128 raw / 16 D4 classes are nontrivial limits with hole-free second approximations;
  - 248 raw / 33 D4 classes are dendrites with holes at level 2.
- Added exact base-4 boundary-Cantor intersection arithmetic, including carry-only singleton intersections.
- Added `verify_order4_certificate.py`, which independently re-enumerates all order-4 masks without importing package code.
- Added v0.3.1 order-4 tests and CI execution of both independent certificate programs.

## 0.2.1 — 2026-08-27

- Strengthened the theorem statement with the sharp corollary that level 2 is the **minimum uniform** finite-detection depth for connected proper order-3 fractal squares.
- Added explicit level-1 counterexamples; canonical mask 79 is the smallest headline witness in the audit table.
- Added exact per-row `K^(2)` witnesses: `V`, `E`, `F`, `beta0`, `beta1`, and Euler characteristic.
- Added a deterministic JSON witness of first-level singleton/multiple intersections and bipartite incidence for every state.
- Added `verify_certificate.py`, a small independent checker that does not import the theorem-generation package.
- Added exact continuum-theory source: Conner--Meilstrup (2012), DOI 10.1016/j.topol.2012.07.001.
- Corrected the Luo--Rao open-problem reference to Section 6, **Question 7**, and cite arXiv:2505.00309v2.
- Added `make_release_zip.py`, which builds the distributable archive from `RELEASE_FILES.txt` plus `MANIFEST.sha256` only.
- Expanded theorem tests from 8 to 10.

## 0.2.0 — 2026-08-27

- Reoriented the project around a computer-assisted theorem rather than the v0.1 atlas.
- Added exact first-level piece-intersection arithmetic for order-3 fractal squares.
- Added exact connectedness and Drozdov--Tetenov dendrite certificates.
- Added exact cubical Betti computation for finite approximations.
- Exhaustively verified the level-2 finite-detection equivalence on 137 connected raw states / 30 D4 classes.
- Replaced blacklist-style release hashing with an explicit release-file allowlist.
