# v0.3.1 release notes

## Maintenance refinement

v0.3.1 is a claim-discipline and CI-integrity refinement of v0.3.0. The mathematical results are unchanged. The release replaces the phrase "first breakdown" with the proved statement **minimum-order breakdown**, and CI now verifies regenerated theorem artifacts against the committed manifest before any manifest-generation step.


## Headline result

v0.3.1 contains an exact self-similar homology theorem for an explicit order-4 fractal-square dendrite:

\[
H_1(K^{(n)};\mathbb Z)\cong\mathbb Z^{9^{n-1}}
\]

for every `n >= 1`, even though the limit `K` is a dendrite and has trivial fundamental group.  Every inclusion-induced map from one finite stage to the preceding stage is zero.

The proof is structural: each new approximation is a tree-gluing of nine copies of the previous one along eight single edges.  The resulting exact f-vector is

\[
F_n=9^n,\qquad E_n=3\cdot9^n+1,\qquad V_n=17\cdot9^{n-1}+2.
\]

## Order-4 finite-detection breakdown

The release also exhausts all connected nondegenerate proper order-4 masks and identifies 49 symmetry classes where the order-3 level-2 equivalence fails.  Sixteen of those classes have simply connected second approximations but nontrivial limiting fundamental group, giving an explicit sharpness obstruction to replacing the published general depth-3 sufficient condition by depth 2.

## Verification

The release includes:

- package tests;
- a retained order-3 standalone certificate checker;
- a new order-4 standalone verifier that independently re-enumerates all 65,534 proper/nonempty masks and recomputes the exact topology;
- deterministic result generation;
- allowlist-only release construction and SHA-256 manifest verification.

## Claim discipline

Recent literature already contains examples where finite approximations and limiting fractal topology disagree.  v0.3.1 therefore does not claim that phenomenon itself as new.  The new candidate results are the exact exponential homology formula with zero bonding maps, the complete order-4 breakdown classification, and the explicit level-2 sharpness witness.
