# Results

Regenerate deterministically with:

```bash
PYTHONPATH=src python run_theorem.py
PYTHONPATH=src python run_order4_theorems.py
```

## Order 3 — retained from v0.2.1

- `order3_finite_detection_raw.csv`: all 137 connected nondegenerate proper order-3 masks.
- `order3_finite_detection_d4.csv`: 30 canonical representatives under `D4`.
- `order3_theorem_summary.json`: theorem counts plus the optimal level-2 detection certificate.

## Order 4 — v0.3.1

- `order4_transient_homology.json`: explicit dendrite mask 5079, overlap-tree certificate, exact Betti checks through depth 6, and the closed-form homology statement.
- `order4_transient_betti.csv`: exact `V,E,F,chi,beta0,beta1` values through depth 6.
- `order4_level2_breakdown_raw.csv`: all 376 connected order-4 masks for which the order-3 level-2 equivalence fails.
- `order4_level2_breakdown_d4.csv`: 49 canonical `D4` representatives of those failures.
- `order4_breakdown_summary.json`: complete connected order-4 counts and explicit sharpness mask 4797.

`verify_order4_certificate.py` imports none of the package code.  It independently enumerates the 4x4 digit universe, reconstructs exact base-4 boundary intersections, rechecks connectedness and dendrite status, computes the cubical topology, and reproduces the headline counts.
