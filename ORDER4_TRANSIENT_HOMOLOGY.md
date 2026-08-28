# Exponential finite-stage homology with zero bonding maps in an order-4 fractal-square dendrite

## 1. The digit set

Let

\[
D_* = \{(0,0),(1,0),(2,0),(0,1),(2,1),(3,1),(0,2),(1,2),(0,3)\}
\subset \{0,1,2,3\}^2.
\]

Top row first, the mask is

```text
#...
##..
#.##
###.
```

Let

\[
K=K(4,D_*)=\frac{K+D_*}{4}
\]

and let

\[
P_n=K^{(n)},\qquad P_0=[0,1]^2,
\]

be the usual square approximations.

## 2. A structural lemma

### Finite-overlap tree lemma

Let `P_0` be contractible and suppose a nested self-similar approximation satisfies

\[
P_{n+1}=\bigcup_{d\in D} S_d(P_n),
\qquad |D|=q,
\]

where at every level the nonempty pairwise intersections of the `q` copies are contractible, there are no nonempty triple intersections, and the nerve is a tree. Then Mayer--Vietoris gives

\[
H_1(P_{n+1};\mathbb Z)\cong \bigoplus_{d\in D}H_1(P_n;\mathbb Z).
\]

Hence, if `r=rank H_1(P_1;Z)`,

\[
\boxed{H_1(P_n;\mathbb Z)\cong \mathbb Z^{r q^{n-1}}.}
\]

Moreover, under these direct-sum identifications, the inclusion-induced bonding map `H_1(P_{n+1}) -> H_1(P_n)` is a direct sum of rescaled copies of `H_1(P_1) -> H_1(P_0)`. Since `P_0` is contractible, every bonding map is zero.

Thus a tree-like self-similar cover can force exponentially many ordinary finite-stage homology classes even though none persists one scale upward. The explicit fractal square below realizes this mechanism while its limiting set is a dendrite.

## 3. Main theorem

### Theorem A — exponential finite-stage homology with zero bonding maps

The limit set `K` is a dendrite.  Nevertheless, for every `n >= 1`,

\[
\boxed{H_1(P_n;\mathbb Z)\cong \mathbb Z^{9^{n-1}}.}
\]

More precisely, the cubical counts are

\[
\boxed{F_n=9^n,}
\]

\[
\boxed{E_n=3\cdot9^n+1,}
\]

\[
\boxed{V_n=17\cdot9^{n-1}+2,}
\]

and therefore

\[
\chi(P_n)=1-9^{n-1},
\qquad
\beta_1(P_n)=9^{n-1}.
\]

The inclusion-induced homomorphism

\[
(i_n)_*:H_1(P_{n+1};\mathbb Z)\longrightarrow H_1(P_n;\mathbb Z)
\]

is the zero map for every `n >= 1`.

Thus the ranks of the first homology groups grow exponentially while every homology class dies under the very next coarser inclusion.  In the limit,

\[
H_1(K;\mathbb Z)=0,
\qquad
\pi_1(K)=1.
\]

The phrase **transient approximation homology** is used here descriptively for this finite-approximation phenomenon; it is not asserted to be standard terminology.

## 4. Why the limit is a dendrite

The only nonempty intersections of distinct first-level copies of `K` occur along the eight pairs

\[
\begin{aligned}
&(0,0)-(1,0),\quad (0,0)-(0,1),\quad (1,0)-(2,0),\quad (2,0)-(2,1),\\
&(0,1)-(0,2),\quad (2,1)-(3,1),\quad (0,2)-(1,2),\quad (0,2)-(0,3).
\end{aligned}
\]

Each limiting intersection is a singleton.  The resulting incidence graph is a tree.

This can be seen from exact boundary traces.  On the left boundary of `P_n` the full vertical interval occurs.  On the right boundary only the base-4 prefix `11...1` occurs, producing one interval of length `4^{-n}`.  On the top boundary only the prefix `00...0` occurs, again producing one interval of length `4^{-n}`.  The bottom boundary contains the all-zero prefix.  Hence the corresponding first-level intersections shrink to singleton points as `n -> infinity`.

There are no diagonal first-level intersections because the required right-hand corners of `K` are absent.

Drozdov--Tetenov's one-point intersection graph criterion therefore certifies that `K` is a dendrite.

## 5. Why the Betti number multiplies by nine

For every `n >= 1`,

\[
P_{n+1}=\bigcup_{d\in D_*}\frac{P_n+d}{4}.
\]

At finite level, the same eight pairwise intersections occur.  Each is now a single closed edge of length

\[
4^{-(n+1)}.
\]

There are no other pairwise intersections and no triple intersections.  The nerve of this nine-set cover is the same eight-edge tree.

Consequently the nine copies can be attached leaf-by-leaf.  Every attachment is along one contractible interval.  Mayer--Vietoris therefore gives

\[
H_1(P_{n+1};\mathbb Z)
\cong
\bigoplus_{d\in D_*}H_1(P_n;\mathbb Z),
\]

so

\[
\beta_1(P_{n+1})=9\,\beta_1(P_n).
\]

The first approximation has one square hole, hence `beta_1(P_1)=1`, proving

\[
\beta_1(P_n)=9^{n-1}.
\]

The same tree gluing gives exact f-vector recurrences:

\[
F_{n+1}=9F_n,
\]

\[
E_{n+1}=9E_n-8,
\]

\[
V_{n+1}=9V_n-16,
\]

with `(V_1,E_1,F_1)=(19,28,9)`.  Solving these recurrences gives the formulas in Theorem A.

## 6. Why every bonding map is zero

At depth `n+1`, there is one canonical square-hole generator inside each selected depth-`n` parent square.  There are exactly

\[
9^n
\]

such parent squares, matching `beta_1(P_{n+1})`.

Each such loop bounds inside its entire parent square, and that parent square belongs to `P_n`.  Hence every basis class becomes null-homologous under the inclusion `P_{n+1} -> P_n`.  Therefore

\[
(i_n)_*=0.
\]

This explains how the finite approximations can carry exponentially increasing homology while the nested limit is a dendrite.

## 7. A second theorem: the published level-3 bound is sharp against replacement by level 2

The repository also exhausts all connected nondegenerate proper order-4 digit sets.

### Theorem B — an order-4 obstruction to replacing level 3 by level 2

There are connected proper order-4 fractal squares for which

\[
\pi_1(K^{(2)})=1
\quad\text{but}\quad
\pi_1(K)\ne1.
\]

One explicit witness is mask `4797`:

```text
#...
.#..
##.#
#.##
```

For this example,

\[
\beta_1(K^{(1)})=0,
\qquad
\beta_1(K^{(2)})=0,
\qquad
\beta_1(K^{(3)})=2,
\]

while exact first-level intersection arithmetic shows that `K` is connected but fails the one-point-intersection condition required of a fractal-square dendrite.  Hence the limiting one-dimensional Peano continuum has nontrivial fundamental group.

Therefore the level-3 sufficient condition of Conner--Kent--Luo--Yang cannot in general be lowered to level 2.

Together with the v0.2.1 order-3 theorem (and the elementary order-2 cases), this makes order 4 the minimum order at which the two-sided level-2 criterion fails.

## 8. Why order 4 is minimal

Order 2 is elementary and can be exhausted without approximation heuristics. Among the 10 connected nondegenerate proper `2 x 2` masks there are three `D_4` classes, represented by masks `3`, `6`, and `7`. The first two are dendrites and have `beta_1(K^(2))=0`; the third is non-dendritic and has `beta_1(K^(2))=1`. Thus the level-2 equivalence has no order-2 exception.

The complete order-3 result retained in this repository proves the same equivalence for all 137 connected nondegenerate proper order-3 masks. Since mask `4797` is an order-4 exception, order 4 is the least grid order at which level-2 detection fails.

## 9. Complete order-4 breakdown counts

Exact enumeration gives:

- 10,877 connected nondegenerate proper raw order-4 states;
- 1,439 `D4` symmetry classes;
- 522 raw / 70 symmetry classes are dendrites;
- 10,355 raw / 1,369 symmetry classes are non-dendrites;
- 376 raw / 49 symmetry classes violate the order-3 level-2 equivalence;
- 128 raw / 16 symmetry classes have `K^(2)` hole-free but nontrivial limiting fundamental group;
- 248 raw / 33 symmetry classes are dendrites despite holes in `K^(2)`.

Thus the transition from order 3 to order 4 is not a single exceptional mask: it is a finite but substantial new regime.

## 10. Relation to current literature

Luo and Rao's survey asks for finite-approximation conditions deciding fundamental-group behavior and explicitly emphasizes that finite approximations can behave differently from the limiting fractal.

Conner, Kent, Luo, and Yang prove the general implication

\[
\pi_1(K^{(3)})=1\Longrightarrow\pi_1(K)=1.
\]

The present package does **not** claim that disagreement between finite approximations and dendritic limits is itself new. Conner--Kent--Luo--Yang already give an order-5 dendritic limit whose finite approximations all have nontrivial fundamental group, and their paper/survey also discuss order-4 finite-stage phenomena. The claimed contribution is narrower:

1. an explicit closed formula for exponentially growing finite-approximation homology of an order-4 dendrite, together with zero bonding maps;
2. a complete order-4 enumeration of the breakdown of the level-2 equivalence; and
3. an explicit order-4 witness showing that the general level-3 bound cannot be replaced by level 2.

No unconditional historical-priority claim is made.

## 11. Terminology note

The July 2026 preprint by Dey and Plaut, *Skeletal Homology* (arXiv:2607.16009), defines **phantom homology** for a different scale-homology quotient. This release therefore deliberately avoids that term. Here we study ordinary cubical homology of the nested approximations `P_n` and their inclusion-induced bonding maps.

## 12. References

- D. Drozdov and A. Tetenov, “On the classification of fractal square dendrites,” *Advances in the Theory of Nonlinear Analysis and its Applications* 7(3) (2023), Article 276.  Corollary 4.2 gives the fractal-square dendrite/intersection-graph criterion.
- J. Luo and H. Rao, “A Survey on the Topology of Fractal Squares,” arXiv:2505.00309v2 (2025), Section 6 / Question 7.
- G. Conner, C. Kent, J. Luo, and Y. Yang, “A Classification of Fractal Squares,” arXiv:2601.02696 (2026), Theorem 2.8.
- I. Dey and C. Plaut, “Skeletal Homology,” arXiv:2607.16009 (2026).
- G. R. Conner and M. Meilstrup, “Deforestation of Peano continua and minimal deformation retracts,” *Topology and its Applications* 159 (2012), 3253–3262.
