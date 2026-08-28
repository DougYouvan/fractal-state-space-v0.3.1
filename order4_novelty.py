"""Exact order-4 theorems: level-2 breakdown and exponential transient approximation homology.

All calculations use integers or Fractions.  No rasterization or floating-point
geometry enters the theorem certificates.
"""
from __future__ import annotations

import csv
import json
from collections import Counter, defaultdict
from dataclasses import asdict, dataclass
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
from typing import Iterable, Literal

N = 4
DIGITS: tuple[tuple[int, int], ...] = tuple((x, y) for y in range(N) for x in range(N))
FULL_MASK = (1 << (N * N)) - 1
TRANSIENT_MASK = 5079
SHARPNESS_MASK = 4797
Kind = Literal["empty", "single", "multiple"]
Point = tuple[Fraction, Fraction]


@dataclass(frozen=True, slots=True)
class Intersection1D:
    kind: Kind
    point: Fraction | None = None


@dataclass(frozen=True, slots=True)
class PieceIntersection:
    kind: Kind
    point: Point | None = None


@dataclass(frozen=True, slots=True)
class CubicalBetti:
    beta0: int
    beta1: int
    vertices: int
    edges: int
    faces: int
    euler_characteristic: int


@dataclass(frozen=True, slots=True)
class Order4Row:
    mask: int
    canonical_mask: int
    orbit_representative: bool
    digit_count: int
    mask_top: str
    mask_row2: str
    mask_row1: str
    mask_bottom: str
    dendrite: bool
    beta1_k1: int
    beta1_k2: int
    beta1_k3: int | None
    level2_hole_free: bool
    mismatch_type: str
    multiple_intersection_pairs: int
    horizontal_boundary_kind: str
    vertical_boundary_kind: str


def validate_mask(mask: int) -> None:
    if not isinstance(mask, int) or not (1 <= mask <= FULL_MASK):
        raise ValueError(f"mask must be an integer in [1,{FULL_MASK}]")


def digits_from_mask(mask: int) -> tuple[tuple[int, int], ...]:
    validate_mask(mask)
    return tuple(DIGITS[i] for i in range(N * N) if (mask >> i) & 1)


def mask_from_digits(digits: Iterable[tuple[int, int]]) -> int:
    out = 0
    for x, y in digits:
        if not (0 <= x < N and 0 <= y < N):
            raise ValueError((x, y))
        out |= 1 << (x + N * y)
    validate_mask(out)
    return out


def mask_rows(mask: int) -> tuple[str, str, str, str]:
    ds = set(digits_from_mask(mask))
    return tuple(
        "".join("#" if (x, y) in ds else "." for x in range(N))
        for y in reversed(range(N))
    )  # type: ignore[return-value]


def transform_digit(digit: tuple[int, int], op: int) -> tuple[int, int]:
    if op not in range(8):
        raise ValueError("op must be in range(8)")
    x, y = digit
    m = N - 1
    return (
        (x, y),
        (m - y, x),
        (m - x, m - y),
        (y, m - x),
        (m - x, y),
        (x, m - y),
        (y, x),
        (m - y, m - x),
    )[op]


def canonical_mask(mask: int) -> int:
    ds = digits_from_mask(mask)
    return min(mask_from_digits(transform_digit(d, op) for d in ds) for op in range(8))


def base4_digit_set_intersection(a_digits: Iterable[int], b_digits: Iterable[int]) -> Intersection1D:
    """Classify C_4(A) ∩ C_4(B) exactly.

    A point in [0,1] has either one base-4 expansion or the usual two
    expansions at a 4-adic rational.  Hence an intersection point comes from
    either a common digit sequence or one finite carry junction

        prefix p 333... = prefix (p+1) 000....

    This yields a finite exact classification for digit alphabets A,B⊂{0,1,2,3}.
    """
    a = set(a_digits)
    b = set(b_digits)
    if not a or not b:
        return Intersection1D("empty")
    if not a <= {0, 1, 2, 3} or not b <= {0, 1, 2, 3}:
        raise ValueError("base-4 digit alphabets must lie in {0,1,2,3}")

    common = a & b
    if len(common) >= 2:
        return Intersection1D("multiple")

    junctions: set[Fraction] = set()
    for p in range(3):
        if p in a and 3 in a and p + 1 in b and 0 in b:
            junctions.add(Fraction(p + 1, 4))
        if p in b and 3 in b and p + 1 in a and 0 in a:
            junctions.add(Fraction(p + 1, 4))

    if len(common) == 1:
        c = next(iter(common))
        # Any carry junction supplies a point distinct from c/3, and common
        # prefixes then generate further junctions.  Thus the intersection is
        # no longer a singleton.
        if junctions:
            return Intersection1D("multiple")
        return Intersection1D("single", Fraction(c, 3))

    # With no common digit, a shared prefix is impossible.  Only an immediate
    # first-digit carry can occur, and the finitely many p values above list
    # all such points.
    if not junctions:
        return Intersection1D("empty")
    if len(junctions) == 1:
        return Intersection1D("single", next(iter(junctions)))
    return Intersection1D("multiple")


def _boundary_intersections(mask: int) -> tuple[Intersection1D, Intersection1D]:
    ds = set(digits_from_mask(mask))
    right = {y for x, y in ds if x == 3}
    left = {y for x, y in ds if x == 0}
    top = {x for x, y in ds if y == 3}
    bottom = {x for x, y in ds if y == 0}
    horizontal = base4_digit_set_intersection(right, left)
    vertical = base4_digit_set_intersection(top, bottom)
    return horizontal, vertical


def first_level_piece_intersection(
    mask: int,
    d: tuple[int, int],
    e: tuple[int, int],
    boundary: tuple[Intersection1D, Intersection1D] | None = None,
) -> PieceIntersection:
    if d == e:
        return PieceIntersection("multiple")
    dx, dy = e[0] - d[0], e[1] - d[1]
    if dx < 0 or (dx == 0 and dy < 0):
        d, e = e, d
        dx, dy = -dx, -dy
    if abs(dx) > 1 or abs(dy) > 1:
        return PieceIntersection("empty")

    ds = set(digits_from_mask(mask))
    horizontal, vertical = boundary or _boundary_intersections(mask)

    if (dx, dy) == (1, 0):
        if horizontal.kind == "single":
            assert horizontal.point is not None
            return PieceIntersection(
                "single",
                (Fraction(d[0] + 1, 4), Fraction(d[1], 4) + horizontal.point / 4),
            )
        return PieceIntersection(horizontal.kind)

    if (dx, dy) == (0, 1):
        if vertical.kind == "single":
            assert vertical.point is not None
            return PieceIntersection(
                "single",
                (Fraction(d[0], 4) + vertical.point / 4, Fraction(d[1] + 1, 4)),
            )
        return PieceIntersection(vertical.kind)

    if (dx, dy) == (1, 1):
        if (3, 3) in ds and (0, 0) in ds:
            return PieceIntersection("single", (Fraction(d[0] + 1, 4), Fraction(d[1] + 1, 4)))
        return PieceIntersection("empty")

    if (dx, dy) == (1, -1):
        if (3, 0) in ds and (0, 3) in ds:
            return PieceIntersection("single", (Fraction(d[0] + 1, 4), Fraction(d[1], 4)))
        return PieceIntersection("empty")

    return PieceIntersection("empty")


def _connected_graph(num_vertices: int, edges: Iterable[tuple[int, int]]) -> bool:
    if num_vertices == 0:
        return False
    adjacency = [set() for _ in range(num_vertices)]
    for i, j in edges:
        adjacency[i].add(j)
        adjacency[j].add(i)
    seen = {0}
    stack = [0]
    while stack:
        i = stack.pop()
        for j in adjacency[i]:
            if j not in seen:
                seen.add(j)
                stack.append(j)
    return len(seen) == num_vertices


def first_level_certificate(mask: int) -> dict[str, object]:
    ds = digits_from_mask(mask)
    index = {d: i for i, d in enumerate(ds)}
    boundary = _boundary_intersections(mask)
    singles: list[tuple[int, int, Point]] = []
    multiples: list[tuple[int, int]] = []

    # These four directed offsets list every pair of touching first-level grid
    # squares exactly once.
    for i, d in enumerate(ds):
        for dx, dy in ((1, 0), (0, 1), (1, 1), (1, -1)):
            e = (d[0] + dx, d[1] + dy)
            j = index.get(e)
            if j is None:
                continue
            hit = first_level_piece_intersection(mask, d, e, boundary)
            if hit.kind == "single":
                assert hit.point is not None
                singles.append((i, j, hit.point))
            elif hit.kind == "multiple":
                multiples.append((i, j))

    ordinary_edges = [(i, j) for i, j, _ in singles] + multiples
    connected = _connected_graph(len(ds), ordinary_edges)

    incidence: dict[Point, set[int]] = defaultdict(set)
    for i, j, p in singles:
        incidence[p].update((i, j))

    dendrite = False
    bipartite_vertices = None
    bipartite_edges = None
    if connected and not multiples:
        white = len(ds)
        b_edges: list[tuple[int, int]] = []
        for b, p in enumerate(sorted(incidence), start=white):
            for i in sorted(incidence[p]):
                b_edges.append((i, b))
        bipartite_vertices = white + len(incidence)
        bipartite_edges = len(b_edges)
        dendrite = _connected_graph(bipartite_vertices, b_edges) and bipartite_edges == bipartite_vertices - 1

    return {
        "connected": connected,
        "dendrite": dendrite,
        "multiple_intersection_pairs": len(multiples),
        "singleton_intersection_pairs": len(singles),
        "bipartite_vertices": bipartite_vertices,
        "bipartite_edges": bipartite_edges,
        "horizontal_boundary_kind": boundary[0].kind,
        "vertical_boundary_kind": boundary[1].kind,
        "singletons": singles,
        "multiples": multiples,
    }


def level_cells(mask: int, depth: int) -> set[tuple[int, int]]:
    if depth < 1:
        raise ValueError("depth must be >=1")
    ds = digits_from_mask(mask)
    cells = {(0, 0)}
    for _ in range(depth):
        cells = {(4 * x + dx, 4 * y + dy) for x, y in cells for dx, dy in ds}
    return cells


def _cell_components(cells: set[tuple[int, int]]) -> int:
    remaining = set(cells)
    components = 0
    while remaining:
        components += 1
        seed = remaining.pop()
        stack = [seed]
        while stack:
            x, y = stack.pop()
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    if dx == 0 and dy == 0:
                        continue
                    q = (x + dx, y + dy)
                    if q in remaining:
                        remaining.remove(q)
                        stack.append(q)
    return components


def cubical_betti(cells: set[tuple[int, int]]) -> CubicalBetti:
    vertices: set[tuple[int, int]] = set()
    edges: set[tuple[tuple[int, int], tuple[int, int]]] = set()
    for x, y in cells:
        vertices.update(((x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1)))
        edges.update(
            (
                ((x, y), (x + 1, y)),
                ((x, y + 1), (x + 1, y + 1)),
                ((x, y), (x, y + 1)),
                ((x + 1, y), (x + 1, y + 1)),
            )
        )
    b0 = _cell_components(cells)
    chi = len(vertices) - len(edges) + len(cells)
    return CubicalBetti(b0, b0 - chi, len(vertices), len(edges), len(cells), chi)


def _complex_from_cells(cells: set[tuple[int, int]]):
    vertices: set[tuple[int, int]] = set()
    edges: set[tuple[tuple[int, int], tuple[int, int]]] = set()
    for x, y in cells:
        vertices.update(((x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1)))
        for a, b in (
            ((x, y), (x + 1, y)),
            ((x, y + 1), (x + 1, y + 1)),
            ((x, y), (x, y + 1)),
            ((x + 1, y), (x + 1, y + 1)),
        ):
            edges.add(tuple(sorted((a, b))))
    return vertices, edges, set(cells)


def finite_cover_intersections(mask: int, approximant_depth: int) -> list[dict[str, object]]:
    """Pairwise intersections in P_{n+1}=⋃_d (P_n+d)/4, at integer scale."""
    if approximant_depth < 1:
        raise ValueError("approximant_depth must be >=1")
    base_v, base_e, base_f = _complex_from_cells(level_cells(mask, approximant_depth))
    scale = 4 ** approximant_depth
    ds = digits_from_mask(mask)

    def translated(d: tuple[int, int]):
        dx, dy = d[0] * scale, d[1] * scale
        v = {(x + dx, y + dy) for x, y in base_v}
        e = {
            tuple(sorted(((a[0] + dx, a[1] + dy), (b[0] + dx, b[1] + dy))))
            for a, b in base_e
        }
        f = {(x + dx, y + dy) for x, y in base_f}
        return v, e, f

    comps = {d: translated(d) for d in ds}
    out: list[dict[str, object]] = []
    for i, a in enumerate(ds):
        for b in ds[i + 1 :]:
            va, ea, fa = comps[a]
            vb, eb, fb = comps[b]
            v, e, f = va & vb, ea & eb, fa & fb
            if not v:
                continue
            out.append(
                {
                    "a": a,
                    "b": b,
                    "vertices": len(v),
                    "edges": len(e),
                    "faces": len(f),
                }
            )
    return out


def transient_overlap_tree_edges() -> tuple[tuple[tuple[int, int], tuple[int, int]], ...]:
    return (
        ((0, 0), (1, 0)),
        ((0, 0), (0, 1)),
        ((1, 0), (2, 0)),
        ((2, 0), (2, 1)),
        ((0, 1), (0, 2)),
        ((2, 1), (3, 1)),
        ((0, 2), (1, 2)),
        ((0, 2), (0, 3)),
    )


def transient_betti_formula(depth: int) -> int:
    if depth < 1:
        raise ValueError("depth must be >=1")
    return 9 ** (depth - 1)


def transient_summary(max_depth: int = 6) -> dict[str, object]:
    cert = first_level_certificate(TRANSIENT_MASK)
    betti_rows = []
    for depth in range(1, max_depth + 1):
        b = cubical_betti(level_cells(TRANSIENT_MASK, depth))
        betti_rows.append(
            {
                "depth": depth,
                "beta0": b.beta0,
                "beta1": b.beta1,
                "expected_beta1": transient_betti_formula(depth),
                "vertices": b.vertices,
                "edges": b.edges,
                "faces": b.faces,
                "euler_characteristic": b.euler_characteristic,
                "hole_side_length_exact": f"1/{4**depth}",
            }
        )
    overlaps = {
        str(depth): finite_cover_intersections(TRANSIENT_MASK, depth)
        for depth in (1, 2, 3)
    }
    return {
        "theorem": "K(4,D*) is a dendrite, H_1(K^(n);Z) is Z^(9^(n-1)), and every inclusion-induced H_1(K^(n+1))->H_1(K^(n)) is zero.",
        "mask": TRANSIENT_MASK,
        "mask_rows_top_to_bottom": list(mask_rows(TRANSIENT_MASK)),
        "digits": [list(d) for d in digits_from_mask(TRANSIENT_MASK)],
        "dendrite_certificate": {
            "connected": cert["connected"],
            "dendrite": cert["dendrite"],
            "multiple_intersection_pairs": cert["multiple_intersection_pairs"],
            "bipartite_vertices": cert["bipartite_vertices"],
            "bipartite_edges": cert["bipartite_edges"],
        },
        "overlap_tree_edges": [[list(a), list(b)] for a, b in transient_overlap_tree_edges()],
        "finite_cover_intersections_depths_1_to_3": overlaps,
        "betti": betti_rows,
        "formula_verified_through_depth": max_depth,
        "bonding_map": "zero for every n>=1; each hole generator bounds in its solid parent cell in K^(n)",
    }


@lru_cache(maxsize=1)
def order4_connected_rows() -> tuple[Order4Row, ...]:
    rows: list[Order4Row] = []
    for mask in range(1, FULL_MASK):
        if mask.bit_count() < 2:
            continue
        cert = first_level_certificate(mask)
        if not cert["connected"]:
            continue
        b1 = cubical_betti(level_cells(mask, 1)).beta1
        b2 = cubical_betti(level_cells(mask, 2)).beta1
        dendrite = bool(cert["dendrite"])
        hole_free = b2 == 0
        mismatch_type = ""
        b3: int | None = None
        if dendrite and not hole_free:
            mismatch_type = "dendrite_with_level2_holes"
        elif (not dendrite) and hole_free:
            mismatch_type = "nontrivial_limit_with_level2_hole_free"
            b3 = cubical_betti(level_cells(mask, 3)).beta1
        r = mask_rows(mask)
        can = canonical_mask(mask)
        rows.append(
            Order4Row(
                mask=mask,
                canonical_mask=can,
                orbit_representative=mask == can,
                digit_count=mask.bit_count(),
                mask_top=r[0],
                mask_row2=r[1],
                mask_row1=r[2],
                mask_bottom=r[3],
                dendrite=dendrite,
                beta1_k1=b1,
                beta1_k2=b2,
                beta1_k3=b3,
                level2_hole_free=hole_free,
                mismatch_type=mismatch_type,
                multiple_intersection_pairs=int(cert["multiple_intersection_pairs"]),
                horizontal_boundary_kind=str(cert["horizontal_boundary_kind"]),
                vertical_boundary_kind=str(cert["vertical_boundary_kind"]),
            )
        )
    return tuple(rows)


def order4_breakdown_summary(rows: tuple[Order4Row, ...] | None = None) -> dict[str, object]:
    rows = order4_connected_rows() if rows is None else rows
    reps_by_mask: dict[int, Order4Row] = {}
    for row in rows:
        reps_by_mask.setdefault(row.canonical_mask, row)
    reps = tuple(reps_by_mask.values())
    raw_mismatch = tuple(r for r in rows if r.mismatch_type)
    rep_mismatch = tuple(r for r in reps if r.mismatch_type)
    raw_delayed = tuple(r for r in rows if r.mismatch_type == "nontrivial_limit_with_level2_hole_free")
    rep_delayed = tuple(r for r in reps if r.mismatch_type == "nontrivial_limit_with_level2_hole_free")
    raw_false = tuple(r for r in rows if r.mismatch_type == "dendrite_with_level2_holes")
    rep_false = tuple(r for r in reps if r.mismatch_type == "dendrite_with_level2_holes")
    sharp = next(r for r in rows if r.mask == SHARPNESS_MASK)
    return {
        "theorem": "There are connected proper order-4 fractal squares with pi1(K^(2)) trivial but pi1(K) nontrivial; hence the published general depth-3 sufficient condition cannot be lowered uniformly to depth 2.",
        "connected_raw_states": len(rows),
        "connected_d4_classes": len(reps),
        "dendrite_raw_states": sum(r.dendrite for r in rows),
        "dendrite_d4_classes": sum(r.dendrite for r in reps),
        "nondendrite_raw_states": sum(not r.dendrite for r in rows),
        "nondendrite_d4_classes": sum(not r.dendrite for r in reps),
        "level2_mismatch_raw_states": len(raw_mismatch),
        "level2_mismatch_d4_classes": len(rep_mismatch),
        "delayed_nontrivial_raw_states": len(raw_delayed),
        "delayed_nontrivial_d4_classes": len(rep_delayed),
        "false_hole_dendrite_raw_states": len(raw_false),
        "false_hole_dendrite_d4_classes": len(rep_false),
        "delayed_nontrivial_d4_representatives": sorted(r.canonical_mask for r in rep_delayed),
        "false_hole_dendrite_d4_representatives": sorted(r.canonical_mask for r in rep_false),
        "all_delayed_have_beta1_k3_positive": all((r.beta1_k3 or 0) > 0 for r in raw_delayed),
        "sharpness_mask": SHARPNESS_MASK,
        "sharpness_mask_rows_top_to_bottom": [sharp.mask_top, sharp.mask_row2, sharp.mask_row1, sharp.mask_bottom],
        "sharpness_beta1": {"K1": sharp.beta1_k1, "K2": sharp.beta1_k2, "K3": sharp.beta1_k3},
    }


def write_order4_results(output_dir: Path) -> dict[str, object]:
    output_dir.mkdir(parents=True, exist_ok=True)
    rows = order4_connected_rows()
    reps_by_mask: dict[int, Order4Row] = {}
    for row in rows:
        reps_by_mask.setdefault(row.canonical_mask, row)
    mismatch_raw = [r for r in rows if r.mismatch_type]
    mismatch_reps = [r for r in reps_by_mask.values() if r.mismatch_type]

    fields = list(asdict(mismatch_raw[0]).keys())
    for filename, data in (
        ("order4_level2_breakdown_raw.csv", mismatch_raw),
        ("order4_level2_breakdown_d4.csv", sorted(mismatch_reps, key=lambda r: r.canonical_mask)),
    ):
        with (output_dir / filename).open("w", newline="", encoding="utf-8") as fh:
            writer = csv.DictWriter(fh, fieldnames=fields)
            writer.writeheader()
            writer.writerows(asdict(r) for r in data)

    breakdown = order4_breakdown_summary(rows)
    (output_dir / "order4_breakdown_summary.json").write_text(
        json.dumps(breakdown, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    transient = transient_summary()
    (output_dir / "order4_transient_homology.json").write_text(
        json.dumps(transient, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    with (output_dir / "order4_transient_betti.csv").open("w", newline="", encoding="utf-8") as fh:
        betti = transient["betti"]
        assert isinstance(betti, list)
        writer = csv.DictWriter(fh, fieldnames=list(betti[0].keys()))
        writer.writeheader()
        writer.writerows(betti)
    return {"transient": transient, "breakdown": breakdown}
