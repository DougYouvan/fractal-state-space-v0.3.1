# The State Space of Fractal Formation — v0.3.1

## Exponential finite-stage homology with zero bonding maps and the order-4 breakdown of level-2 detection

v0.3.1 moves beyond the finite order-3 classification theorem in v0.2.1.  Its main result is an analytic, exact self-similar homology theorem for an explicit order-4 fractal-square dendrite.

For

\[
D_* = \{(0,0),(1,0),(2,0),(0,1),(2,1),(3,1),(0,2),(1,2),(0,3)\}
\]

with mask

```text
#...
##..
#.##
###.
```

let

\[
K=K(4,D_*)
\]

and let `K^(n)` be the usual finite square approximations.

## Main theorem: exponential finite-stage homology with zero bonding maps

The limiting fractal `K` is a dendrite, so

\[
\pi_1(K)=1,
\qquad
H_1(K;\mathbb Z)=0.
\]

Nevertheless, for every `n >= 1`,

\[
\boxed{H_1(K^{(n)};\mathbb Z)\cong \mathbb Z^{9^{n-1}}.}
\]

The exact finite cubical counts are

\[
F_n=9^n,
\qquad
E_n=3\cdot9^n+1,
\qquad
V_n=17\cdot9^{n-1}+2,
\]

so

\[
\boxed{\beta_1(K^{(n)})=9^{n-1}.}
\]

Even more sharply, every inclusion-induced map

\[
H_1(K^{(n+1)};\mathbb Z)\longrightarrow H_1(K^{(n)};\mathbb Z)
\]

is the **zero homomorphism**.  The finite-stage homology therefore grows exponentially while every generation of classes dies at the immediately preceding scale.

The proof is structural, not an extrapolation from computed values: every `K^(n+1)` is a tree-gluing of nine copies of `K^(n)` along eight single contractible edges.  Mayer--Vietoris gives the homology recurrence exactly.

The full proof is in [`notes/ORDER4_TRANSIENT_HOMOLOGY.md`](notes/ORDER4_TRANSIENT_HOMOLOGY.md).

## Second theorem: the published level-3 bound is sharp against replacement by level 2

v0.2.1 established for the complete connected proper order-3 class that

\[
\pi_1(K)=1\iff\pi_1(K^{(2)})=1.
\]

That equivalence fails for the first time at order 4.

An explicit witness is mask `4797`:

```text
#...
.#..
##.#
#.##
```

for which

\[
\beta_1(K^{(1)})=0,
\qquad
\beta_1(K^{(2)})=0,
\qquad
\beta_1(K^{(3)})=2,
\]

but the limiting fractal is connected and not a dendrite, hence has nontrivial fundamental group.

Thus the general level-3 sufficient theorem of Conner--Kent--Luo--Yang is sharp with respect to replacing `3` by `2`.

## Complete exact order-4 enumeration

The release independently enumerates all `2^16-2` nonempty proper order-4 masks and retains the connected nondegenerate ones.  It finds:

- **10,877** connected raw states;
- **1,439** `D4` symmetry classes;
- **522 / 70** raw / symmetry-class dendrites;
- **10,355 / 1,369** raw / symmetry-class non-dendrites;
- **376 / 49** raw / symmetry classes where the order-3 level-2 equivalence fails;
- **128 / 16** with `K^(2)` hole-free but nontrivial limiting fundamental group;
- **248 / 33** dendrites whose second approximation nevertheless has holes.

All first-level fractal-piece intersections are decided with exact base-4 expansion arithmetic.  Finite approximations use exact integer cubical complexes.

## Relation to current literature

Luo and Rao's survey, arXiv:2505.00309v2, Section 6 / Question 7, asks for finite-approximation criteria for fundamental groups and discusses examples where finite-stage topology does not faithfully represent the limiting fractal.  Conner, Kent, Luo, and Yang, arXiv:2601.02696, Theorem 2.8, prove the general sufficient implication

\[
\pi_1(K^{(3)})=1\Longrightarrow\pi_1(K)=1.
\]

Accordingly, this repository does **not** claim that finite/limit disagreement itself is new; the 2026 classification paper already gives such examples, including a dendritic limit with nontrivial finite-stage fundamental groups.  The novelty claim is deliberately narrower: the exact exponential homology formula with zero bonding maps, the exhaustive order-4 breakdown classification, and the explicit **false-negative level-2 witness** with trivial `pi_1(K^(2))` but nontrivial `pi_1(K)`.

A July 2026 preprint by Dey and Plaut uses the phrase **phantom homology** for a different skeletal/Vietoris--Rips construction.  This release deliberately avoids that term.

Targeted literature searches performed for this release did not locate these exact statements.  No unconditional historical-priority claim is made.

## Reproduce

Python 3.10+; no runtime dependencies.

```bash
PYTHONPATH=src python run_theorem.py
PYTHONPATH=src python run_order4_theorems.py
PYTHONPATH=src pytest -q
python verify_certificate.py
python verify_order4_certificate.py
python make_manifest.py
python verify_release.py
python make_release_zip.py
```

## Result files

### v0.2.1 theorem retained

- `results/order3_finite_detection_raw.csv`
- `results/order3_finite_detection_d4.csv`
- `results/order3_theorem_summary.json`

### v0.3.1 results

- `results/order4_transient_homology.json` — theorem witness, overlap tree, and exact finite checks.
- `results/order4_transient_betti.csv` — exact `V,E,F,chi,beta_0,beta_1` through depth 6.
- `results/order4_level2_breakdown_raw.csv` — all 376 raw order-4 level-2 mismatches.
- `results/order4_level2_breakdown_d4.csv` — the 49 symmetry representatives.
- `results/order4_breakdown_summary.json` — complete order-4 counts and the sharpness witness.

## References

- D. Drozdov and A. Tetenov, “On the classification of fractal square dendrites,” *Advances in the Theory of Nonlinear Analysis and its Applications* 7(3) (2023), Article 276.
- G. R. Conner and M. Meilstrup, “Deforestation of Peano continua and minimal deformation retracts,” *Topology and its Applications* 159(15) (2012), 3253–3262.
- J. Luo and H. Rao, “A Survey on the Topology of Fractal Squares,” arXiv:2505.00309v2 (2025).
- G. Conner, C. Kent, J. Luo, and Y. Yang, “A Classification of Fractal Squares,” arXiv:2601.02696 (2026).
- I. Dey and C. Plaut, “Skeletal Homology,” arXiv:2607.16009 (2026).

## License

MIT.
