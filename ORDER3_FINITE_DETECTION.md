# Optimal order-3 finite detection of the fundamental group

## 1. The theorem and its sharpness

Let

\[
2\le |\mathcal D|\le8,\qquad \mathcal D\subset\{0,1,2\}^2,
\]

and let

\[
K=K(3,\mathcal D)=\frac{K+\mathcal D}{3}
\]

be connected.  Put

\[
K^{(0)}=[0,1]^2,\qquad K^{(n+1)}=\frac{K^{(n)}+\mathcal D}{3}.
\]

### Theorem

For every connected, nondegenerate, proper order-3 fractal square,

\[
\boxed{\pi_1(K)=1\iff \pi_1(K^{(2)})=1.}
\]

Equivalently,

\[
\boxed{K\text{ is a dendrite}\iff\beta_1(K^{(2)})=0.}
\]

### Corollary (optimal uniform depth)

Level 2 is the least uniform approximation depth with this property.  Level 1 fails: for example canonical mask 79 has

\[
\beta_1(K^{(1)})=0,\qquad \beta_1(K^{(2)})=1,
\]

and its exact intersection graph is not a tree.  In fact the exhaustive audit contains many such level-1 counterexamples.  Since level 2 succeeds on all connected proper order-3 states,

\[
\boxed{j_{\min}=2.}
\]

The computer-assisted portion is a finite lemma over the complete order-3 digit universe.  It uses no floating-point arithmetic.

---

## 2. Published reductions

### 2.1 Connectedness

First-level piece intersections are computed exactly.  Connectedness of the ordinary first-level intersection graph is used as the exact connectedness criterion for the self-similar attractor.

### 2.2 Dendrite criterion

Drozdov and Tetenov prove:

> A fractal square is a dendrite if and only if its bipartite intersection graph is a tree.

This is Corollary 4.2 of:

D. Drozdov and A. Tetenov, “On the classification of fractal square dendrites,” *Advances in the Theory of Nonlinear Analysis and its Applications* 7(3) (2023), Article 276, DOI 10.17762/atnaa.v7.i3.276.

The program therefore certifies the limiting-set dendrite predicate from exact first-level intersection data rather than from rendered images.

### 2.3 Trivial fundamental group versus dendrite

Luo and Rao summarize that every component of a proper fractal square is a Peano continuum and has topological dimension one (Section 6 of arXiv:2505.00309v2).

For the precise continuum-theory bridge, Conner and Meilstrup state in their treatment of one-dimensional Peano continua that the simply connected one-dimensional Peano continua are exactly dendrites; dendrites are strongly contractible.  See Section 4 of:

G. R. Conner and M. Meilstrup, “Deforestation of Peano continua and minimal deformation retracts,” *Topology and its Applications* 159(15) (2012), 3253–3262, especially p. 3258, DOI 10.1016/j.topol.2012.07.001.

Thus, for the connected proper fractal squares considered here,

\[
\pi_1(K)=1\iff K\text{ is a dendrite}.
\]

For each finite connected planar square complex \(K^{(n)}\), the fundamental group is free and its rank equals \(\beta_1\).  Hence

\[
\pi_1(K^{(n)})=1\iff\beta_1(K^{(n)})=0.
\]

---

## 3. Exact first-level intersection arithmetic

Let first-level pieces be indexed by digits \(d=(x,y)\in\mathcal D\).  Distinct bounding squares can meet only for a displacement in

\[
\{-1,0,1\}^2\setminus\{(0,0)\}.
\]

Corner contacts reduce to exact endpoint conditions.  Side contacts reduce to intersections of one-dimensional homogeneous ternary digit sets.  A ternary point has at most two ternary expansions, with the sole ambiguity

\[
0.w\,a222\ldots=0.w\,(a+1)000\ldots,
\qquad a\in\{0,1\}.
\]

Therefore each first-level pair is classified exactly as

\[
\varnothing,\qquad\{p\},\qquad\text{or more than one point}.
\]

Singleton coordinates are stored as `fractions.Fraction` values.  The release CSV now records a complete JSON witness of all singleton and multiple first-level pair intersections and the induced bipartite incidence relation.

---

## 4. The finite order-3 lemma

### Lemma

Among all connected, nondegenerate, proper order-3 digit sets,

\[
\Gamma(\mathcal D)\text{ is a tree}
\iff
\beta_1(K^{(2)})=0,
\]

where \(\Gamma(\mathcal D)\) is the Drozdov--Tetenov bipartite intersection graph when the one-point intersection property holds; if that property fails, the left side is false.

### Complete universe

There are \(2^9=512\) binary digit masks.  Remove the empty mask, the full mask, and singleton masks, then select the connected attractors by the exact first-level intersection graph.  Exactly

\[
137
\]

connected nondegenerate proper masks remain.  Under \(D_4\), they reduce to

\[
30
\]

symmetry classes.

For every raw state, the release records and verifies:

1. the exact first-level piece-intersection witness;
2. the one-point intersection predicate;
3. the complete bipartite incidence relation;
4. its vertex and edge counts and tree predicate;
5. the exact integer cells of \(K^{(2)}\) reconstructed from the mask;
6. \(V,E,F,\chi,\beta_0,\beta_1\) for the closed square complex;
7. agreement between the tree predicate and \(\beta_1(K^{(2)})=0\).

The result is

\[
18\text{ dendrite states}=18\text{ level-2 hole-free states},
\]

\[
119\text{ non-dendrite states}=119\text{ level-2 hole-bearing states},
\]

with

\[
\boxed{0\text{ mismatches}.}
\]

After symmetry reduction: 7 dendrite classes and 23 non-dendrite classes.

The separate `verify_certificate.py` checker imports none of the theorem-generation package.  It independently reconstructs \(K^{(2)}\) from each mask and checks the recorded cell-complex arithmetic and explicit bipartite incidence witness.

---

## 5. Proof

Let \(K\) satisfy the hypotheses.

**Forward direction.** Suppose \(\pi_1(K)=1\).  Since \(K\) is a one-dimensional Peano continuum, it is a dendrite.  By Drozdov--Tetenov, its bipartite intersection graph is a tree.  By the finite order-3 lemma,

\[
\beta_1(K^{(2)})=0,
\]

hence \(\pi_1(K^{(2)})=1\).

**Reverse direction.** Suppose \(\pi_1(K^{(2)})=1\).  Then \(\beta_1(K^{(2)})=0\).  The finite lemma implies that the bipartite intersection graph is a tree.  Drozdov--Tetenov then imply that \(K\) is a dendrite, so \(K\) is contractible and \(\pi_1(K)=1\).

Therefore

\[
\boxed{\pi_1(K)=1\iff\pi_1(K^{(2)})=1.}
\]

For optimality, mask 79 is connected and proper, has \(\beta_1(K^{(1)})=0\), but has non-tree limiting intersection graph and \(\beta_1(K^{(2)})=1\).  Hence level 1 cannot detect triviality uniformly.  The theorem proves level 2 can.  Therefore the minimum uniform depth is exactly 2.

---

## 6. Thirty-class audit table

`pattern` is top/middle/bottom.  `tree` is the exact limiting-set dendrite predicate.

| mask | pattern | |D| | beta1 K1 | beta1 K2 | beta1 K3 | one-point | tree |
|---:|:---|---:|---:|---:|---:|:---:|:---:|
| 7 | `.../.../###` | 3 | 0 | 0 | 0 | True | True |
| 56 | `.../###/...` | 3 | 0 | 0 | 0 | True | True |
| 79 | `#../#../###` | 5 | 0 | 1 | 6 | True | False |
| 84 | `#../.#./..#` | 3 | 0 | 0 | 0 | True | True |
| 87 | `#../.#./###` | 5 | 0 | 1 | 6 | True | False |
| 95 | `#../##./###` | 6 | 0 | 3 | 21 | True | False |
| 111 | `#../#.#/###` | 6 | 0 | 1 | 9 | False | False |
| 119 | `#../.##/###` | 6 | 0 | 4 | 31 | False | False |
| 121 | `#../###/#..` | 5 | 0 | 0 | 0 | True | True |
| 123 | `#../###/##.` | 6 | 0 | 1 | 7 | True | False |
| 124 | `#../###/..#` | 5 | 0 | 0 | 0 | True | True |
| 125 | `#../###/#.#` | 6 | 0 | 1 | 9 | False | False |
| 126 | `#../###/.##` | 6 | 0 | 4 | 25 | True | False |
| 127 | `#../###/###` | 7 | 0 | 3 | 28 | False | False |
| 186 | `.#./###/.#.` | 5 | 0 | 0 | 0 | True | True |
| 187 | `.#./###/##.` | 6 | 0 | 1 | 7 | True | False |
| 191 | `.#./###/###` | 7 | 0 | 2 | 20 | False | False |
| 231 | `##./..#/###` | 6 | 0 | 3 | 25 | False | False |
| 238 | `##./#.#/.##` | 6 | 1 | 7 | 43 | True | False |
| 239 | `##./#.#/###` | 7 | 1 | 9 | 71 | False | False |
| 247 | `##./.##/###` | 7 | 0 | 6 | 55 | False | False |
| 254 | `##./###/.##` | 7 | 0 | 6 | 48 | True | False |
| 255 | `##./###/###` | 8 | 0 | 4 | 46 | False | False |
| 341 | `#.#/.#./#.#` | 5 | 0 | 0 | 0 | True | True |
| 343 | `#.#/.#./###` | 6 | 0 | 3 | 27 | False | False |
| 351 | `#.#/##./###` | 7 | 0 | 6 | 60 | False | False |
| 367 | `#.#/#.#/###` | 7 | 0 | 4 | 40 | False | False |
| 381 | `#.#/###/#.#` | 7 | 0 | 4 | 40 | False | False |
| 383 | `#.#/###/###` | 8 | 0 | 5 | 55 | False | False |
| 495 | `###/#.#/###` | 8 | 1 | 9 | 73 | False | False |

The full 137-row witness is in `results/order3_finite_detection_raw.csv`.

---

## 7. External order-3 cross-check

For \(|\mathcal D|=5\), Luo--Rao summarize six connected congruence classes: four dendrites and two connected continua with nontrivial fundamental group.  The independent enumeration here produces exactly

\[
4\text{ tree / level-2-hole-free},\qquad
2\text{ non-tree / level-2-holey}.
\]

This classification is not hard-coded.

---

## 8. Relation to the open problem and novelty boundary

Luo and Rao, arXiv:2505.00309v2, Section 6, Question 7, ask for conditions on early approximations \(K^{(j)}\), suggesting \(j\le4\), that decide whether \(\pi_1(K)\) is nontrivial.

Conner--Kent--Luo--Yang, arXiv:2601.02696v1 (2026), prove a general level-3 sufficient implication.  Higher-order examples show that finite-stage converses require care.

The claim here is deliberately narrower and sharper:

> **For the complete connected proper order-3 class, the second approximation detects triviality of the limiting fundamental group, and depth 2 is optimal as a uniform bound.**

No claim of uncontested historical priority is made.
