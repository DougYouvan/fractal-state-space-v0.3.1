"""Exact topology primitives for order-3 fractal squares.

No floating point arithmetic is used.  First-level piece intersections are
reduced to intersections of one-dimensional ternary digit sets on the four
sides of the unit square, plus the four corners.
"""
from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations
from typing import Iterable, Literal

from .core import digits_from_mask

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
class DendriteCertificate:
    one_point_intersection: bool
    ordinary_graph_connected: bool
    bipartite_graph_connected: bool | None
    bipartite_vertices: int | None
    bipartite_edges: int | None
    shared_points: int
    multiple_intersection_pairs: int
    intersection_graph_tree: bool


@dataclass(frozen=True, slots=True)
class CubicalBetti:
    beta0: int
    beta1: int
    vertices: int
    edges: int
    faces: int
    euler_characteristic: int


def ternary_digit_set_intersection(
    a_digits: Iterable[int], b_digits: Iterable[int]
) -> Intersection1D:
    """Classify C(A) intersection C(B) for homogeneous ternary digit sets.

    C(A) consists of numbers in [0,1] admitting a ternary expansion using
    only digits in A.  A point has at most two ternary expansions; the only
    ambiguity is a finite prefix followed by a/222... versus (a+1)/000....
    This gives an exact finite classification for A,B subsets of {0,1,2}.
    """
    a = set(a_digits)
    b = set(b_digits)
    if not a or not b:
        return Intersection1D("empty")
    if not a <= {0, 1, 2} or not b <= {0, 1, 2}:
        raise ValueError("ternary digit alphabets must be subsets of {0,1,2}")

    common = a & b

    def has_junction(pivot: int) -> bool:
        # 0.(prefix) pivot 222... = 0.(prefix) (pivot+1) 000...
        return (
            pivot in a
            and 2 in a
            and pivot + 1 in b
            and 0 in b
        ) or (
            pivot in b
            and 2 in b
            and pivot + 1 in a
            and 0 in a
        )

    junction = any(has_junction(p) for p in (0, 1))
    if len(common) >= 2:
        return Intersection1D("multiple")
    if len(common) == 1:
        if junction:
            return Intersection1D("multiple")
        c = next(iter(common))
        return Intersection1D("single", Fraction(c, 2))

    # With no common digit there cannot be a dual-expansion junction: a
    # junction necessarily shares tail digit 0 (pivot 0) or 2 (pivot 1).
    return Intersection1D("empty")


def first_level_piece_intersection(
    mask: int, d: tuple[int, int], e: tuple[int, int]
) -> PieceIntersection:
    """Classify f_d(K) intersection f_e(K) exactly for an order-3 square."""
    if d == e:
        return PieceIntersection("multiple")

    # Orient the pair so dx>0, or dx=0 and dy>0.
    dx, dy = e[0] - d[0], e[1] - d[1]
    if dx < 0 or (dx == 0 and dy < 0):
        d, e = e, d
        dx, dy = -dx, -dy
    if abs(dx) > 1 or abs(dy) > 1:
        return PieceIntersection("empty")

    digits = set(digits_from_mask(mask))
    third = Fraction(1, 3)

    if (dx, dy) == (1, 0):
        right = {y for x, y in digits if x == 2}
        left = {y for x, y in digits if x == 0}
        hit = ternary_digit_set_intersection(right, left)
        if hit.kind == "single":
            assert hit.point is not None
            return PieceIntersection(
                "single",
                (Fraction(d[0] + 1, 3), Fraction(d[1], 3) + hit.point * third),
            )
        return PieceIntersection(hit.kind)

    if (dx, dy) == (0, 1):
        top = {x for x, y in digits if y == 2}
        bottom = {x for x, y in digits if y == 0}
        hit = ternary_digit_set_intersection(top, bottom)
        if hit.kind == "single":
            assert hit.point is not None
            return PieceIntersection(
                "single",
                (Fraction(d[0], 3) + hit.point * third, Fraction(d[1] + 1, 3)),
            )
        return PieceIntersection(hit.kind)

    if (dx, dy) == (1, 1):
        if (2, 2) in digits and (0, 0) in digits:
            return PieceIntersection(
                "single", (Fraction(d[0] + 1, 3), Fraction(d[1] + 1, 3))
            )
        return PieceIntersection("empty")

    if (dx, dy) == (1, -1):
        if (2, 0) in digits and (0, 2) in digits:
            return PieceIntersection(
                "single", (Fraction(d[0] + 1, 3), Fraction(d[1], 3))
            )
        return PieceIntersection("empty")

    return PieceIntersection("empty")


def _piece_intersection_lists(mask: int):
    digits = digits_from_mask(mask)
    singles: list[tuple[int, int, Point]] = []
    multiples: list[tuple[int, int]] = []
    for i, j in combinations(range(len(digits)), 2):
        hit = first_level_piece_intersection(mask, digits[i], digits[j])
        if hit.kind == "single":
            assert hit.point is not None
            singles.append((i, j, hit.point))
        elif hit.kind == "multiple":
            multiples.append((i, j))
    return digits, singles, multiples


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


def attractor_connected(mask: int) -> bool:
    """Exact connectedness via the ordinary first-level intersection graph."""
    digits, singles, multiples = _piece_intersection_lists(mask)
    edges = [(i, j) for i, j, _ in singles] + multiples
    return _connected_graph(len(digits), edges)


def dendrite_certificate(mask: int) -> DendriteCertificate:
    """Exact certificate for the Drozdov--Tetenov dendrite criterion."""
    digits, singles, multiples = _piece_intersection_lists(mask)
    ordinary_edges = [(i, j) for i, j, _ in singles] + multiples
    ordinary_connected = _connected_graph(len(digits), ordinary_edges)
    one_point = not multiples

    incidence: dict[Point, set[int]] = defaultdict(set)
    for i, j, point in singles:
        incidence[point].add(i)
        incidence[point].add(j)

    if not one_point:
        return DendriteCertificate(
            one_point_intersection=False,
            ordinary_graph_connected=ordinary_connected,
            bipartite_graph_connected=None,
            bipartite_vertices=None,
            bipartite_edges=None,
            shared_points=len(incidence),
            multiple_intersection_pairs=len(multiples),
            intersection_graph_tree=False,
        )

    white_count = len(digits)
    black_points = list(incidence)
    black_index = {p: white_count + i for i, p in enumerate(black_points)}
    bipartite_edges: set[tuple[int, int]] = set()
    for point, pieces in incidence.items():
        b = black_index[point]
        for i in pieces:
            bipartite_edges.add((i, b))
    vertices = white_count + len(black_points)
    connected = _connected_graph(vertices, bipartite_edges)
    edge_count = len(bipartite_edges)
    tree = ordinary_connected and connected and edge_count == vertices - 1
    return DendriteCertificate(
        one_point_intersection=True,
        ordinary_graph_connected=ordinary_connected,
        bipartite_graph_connected=connected,
        bipartite_vertices=vertices,
        bipartite_edges=edge_count,
        shared_points=len(incidence),
        multiple_intersection_pairs=0,
        intersection_graph_tree=tree,
    )



def first_level_intersection_witness(mask: int) -> dict[str, object]:
    """Return a deterministic JSON-serializable witness for first-level intersections.

    Piece labels are the exact digit coordinates. Singleton records contain both
    participating digits and the exact rational intersection point. Multiple
    records identify pairs whose intersection contains more than one point.
    The bipartite incidence list is suitable for an independent tree checker.
    """
    digits, singles, multiples = _piece_intersection_lists(mask)

    def frac_text(q: Fraction) -> str:
        return str(q.numerator) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"

    singleton_records = []
    incidence: dict[Point, set[int]] = defaultdict(set)
    for i, j, point in singles:
        incidence[point].add(i)
        incidence[point].add(j)
        singleton_records.append(
            {
                "a": list(digits[i]),
                "b": list(digits[j]),
                "point": [frac_text(point[0]), frac_text(point[1])],
            }
        )

    multiple_records = [
        {"a": list(digits[i]), "b": list(digits[j])}
        for i, j in multiples
    ]

    incidence_records = []
    for point in sorted(incidence):
        incidence_records.append(
            {
                "point": [frac_text(point[0]), frac_text(point[1])],
                "pieces": [list(digits[i]) for i in sorted(incidence[point])],
            }
        )

    return {
        "pieces": [list(d) for d in digits],
        "singletons": singleton_records,
        "multiples": multiple_records,
        "bipartite_incidence": incidence_records,
    }

def level_cells(mask: int, depth: int) -> set[tuple[int, int]]:
    """Integer cells of K^(depth), scaled by 3^depth."""
    if depth < 1:
        raise ValueError("depth must be >= 1")
    digits = digits_from_mask(mask)
    cells = {(0, 0)}
    for _ in range(depth):
        cells = {
            (3 * x + dx, 3 * y + dy)
            for x, y in cells
            for dx, dy in digits
        }
    return cells


def _cell_components(cells: set[tuple[int, int]]) -> int:
    """Components of a union of closed unit squares (corner contact counts)."""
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
    """Exact beta_0 and beta_1 of a finite planar closed-square complex."""
    if not cells:
        return CubicalBetti(0, 0, 0, 0, 0, 0)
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
    # A compact subset of the plane has no H_2.  Euler-Poincare gives b1=b0-chi.
    b1 = b0 - chi
    return CubicalBetti(b0, b1, len(vertices), len(edges), len(cells), chi)
