"""Small independent checker for the v0.2.1 exhaustive theorem certificate.

This file intentionally does not import fractal_state_space.  It reconstructs the
second approximation directly from each mask, verifies V/E/F and Betti numbers,
and checks the explicit first-level bipartite-incidence witness recorded in CSV.
"""
from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "results" / "order3_finite_detection_raw.csv"


def digits(mask: int) -> list[tuple[int, int]]:
    return [(x, y) for y in range(3) for x in range(3) if (mask >> (x + 3 * y)) & 1]


def level_cells(mask: int, depth: int) -> set[tuple[int, int]]:
    cells = {(0, 0)}
    ds = digits(mask)
    for _ in range(depth):
        cells = {(3 * x + dx, 3 * y + dy) for x, y in cells for dx, dy in ds}
    return cells


def components(cells: set[tuple[int, int]]) -> int:
    remaining = set(cells)
    count = 0
    while remaining:
        count += 1
        seed = remaining.pop()
        stack = [seed]
        while stack:
            x, y = stack.pop()
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    if dx == dy == 0:
                        continue
                    q = (x + dx, y + dy)
                    if q in remaining:
                        remaining.remove(q)
                        stack.append(q)
    return count


def cubical_counts(cells: set[tuple[int, int]]) -> tuple[int, int, int, int, int, int]:
    vertices: set[tuple[int, int]] = set()
    edges: set[tuple[tuple[int, int], tuple[int, int]]] = set()
    for x, y in cells:
        vertices.update(((x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1)))
        edges.update((
            ((x, y), (x + 1, y)),
            ((x, y + 1), (x + 1, y + 1)),
            ((x, y), (x, y + 1)),
            ((x + 1, y), (x + 1, y + 1)),
        ))
    b0 = components(cells)
    chi = len(vertices) - len(edges) + len(cells)
    b1 = b0 - chi
    return b0, b1, len(vertices), len(edges), len(cells), chi


def graph_connected(vertices: list[str], edges: set[tuple[str, str]]) -> bool:
    if not vertices:
        return False
    adj = {v: set() for v in vertices}
    for a, b in edges:
        adj[a].add(b)
        adj[b].add(a)
    seen = {vertices[0]}
    stack = [vertices[0]]
    while stack:
        v = stack.pop()
        for w in adj[v]:
            if w not in seen:
                seen.add(w)
                stack.append(w)
    return len(seen) == len(vertices)


def tree_from_witness(w: dict[str, object]) -> tuple[bool, int | None, int | None]:
    pieces = [tuple(p) for p in w["pieces"]]  # type: ignore[index]
    multiples = w["multiples"]  # type: ignore[index]
    if multiples:
        return False, None, None

    # Independently reconstruct point-to-piece incidence from singleton pair records.
    from_singletons: dict[tuple[str, str], set[tuple[int, int]]] = {}
    for rec in w["singletons"]:  # type: ignore[index]
        p = tuple(rec["point"])
        from_singletons.setdefault(p, set()).update((tuple(rec["a"]), tuple(rec["b"])))

    recorded: dict[tuple[str, str], set[tuple[int, int]]] = {}
    for rec in w["bipartite_incidence"]:  # type: ignore[index]
        p = tuple(rec["point"])
        recorded[p] = {tuple(q) for q in rec["pieces"]}
    if from_singletons != recorded:
        raise AssertionError("incidence witness does not match singleton records")

    pnodes = {p: f"q:{p[0]},{p[1]}" for p in recorded}
    piece_nodes = {d: f"d:{d[0]},{d[1]}" for d in pieces}
    vertices = list(piece_nodes.values()) + list(pnodes.values())
    edges: set[tuple[str, str]] = set()
    for p, ds in recorded.items():
        for d in ds:
            edges.add((piece_nodes[d], pnodes[p]))
    connected = graph_connected(vertices, edges)
    return connected and len(edges) == len(vertices) - 1, len(vertices), len(edges)


def as_bool(s: str) -> bool:
    if s == "True":
        return True
    if s == "False":
        return False
    raise ValueError(s)


def main() -> None:
    rows = list(csv.DictReader(RAW.open(newline="", encoding="utf-8")))
    assert len(rows) == 137
    assert len({int(r["mask"]) for r in rows}) == 137

    tree_count = 0
    hole_free_count = 0
    level1_counterexamples = []

    for r in rows:
        mask = int(r["mask"])
        ds = digits(mask)
        assert len(ds) == int(r["digit_count"])

        b0, b1, v, e, f, chi = cubical_counts(level_cells(mask, 2))
        assert b0 == int(r["k2_beta0"])
        assert b1 == int(r["beta1_k2"])
        assert v == int(r["k2_vertices"])
        assert e == int(r["k2_edges"])
        assert f == int(r["k2_faces"])
        assert chi == int(r["k2_euler_characteristic"])
        assert f == len(ds) ** 2

        w = json.loads(r["first_level_witness_json"])
        assert [tuple(p) for p in w["pieces"]] == ds
        tree, bv, be = tree_from_witness(w)
        recorded_tree = as_bool(r["intersection_graph_tree"])
        assert tree == recorded_tree
        if bv is None:
            assert r["bipartite_vertices"] == ""
            assert r["bipartite_edges"] == ""
        else:
            assert bv == int(r["bipartite_vertices"])
            assert be == int(r["bipartite_edges"])

        hole_free = b1 == 0
        assert hole_free == as_bool(r["k2_hole_free"])
        assert hole_free == recorded_tree
        tree_count += int(tree)
        hole_free_count += int(hole_free)

        if as_bool(r["orbit_representative"]) and (not tree) and int(r["beta1_k1"]) == 0:
            level1_counterexamples.append(mask)

    assert tree_count == 18
    assert hole_free_count == 18
    assert level1_counterexamples
    assert 79 in level1_counterexamples
    print("PASS independent certificate checker: 137/137 rows")
    print(f"PASS dendrite/level-2-hole-free count: {tree_count}")
    print(f"PASS level-1 fails uniformly; representative counterexamples: {level1_counterexamples}")
    print("PASS minimum uniform detection depth: 2")


if __name__ == "__main__":
    main()
