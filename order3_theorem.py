"""Exhaustive exact certificate for the order-3 finite-detection theorem."""
from __future__ import annotations

import csv
import json
from collections import Counter
from dataclasses import asdict, dataclass
from pathlib import Path

from .core import FULL_MASK, mask_rows
from .symmetry import canonical_mask
from .topology import (
    attractor_connected,
    cubical_betti,
    dendrite_certificate,
    first_level_intersection_witness,
    level_cells,
)


@dataclass(frozen=True, slots=True)
class TheoremRow:
    mask: int
    canonical_mask: int
    orbit_representative: bool
    digit_count: int
    mask_top: str
    mask_middle: str
    mask_bottom: str
    beta1_k1: int
    beta1_k2: int
    beta1_k3: int
    k2_beta0: int
    k2_vertices: int
    k2_edges: int
    k2_faces: int
    k2_euler_characteristic: int
    one_point_intersection: bool
    multiple_intersection_pairs: int
    shared_points: int
    bipartite_vertices: int | None
    bipartite_edges: int | None
    intersection_graph_tree: bool
    k2_hole_free: bool
    finite_detection_agrees: bool
    first_level_witness_json: str


def analyze_mask(mask: int) -> TheoremRow:
    if mask in (0, FULL_MASK) or mask.bit_count() < 2:
        raise ValueError("the theorem universe uses nondegenerate proper masks")
    if not attractor_connected(mask):
        raise ValueError("mask does not have connected attractor")
    cert = dendrite_certificate(mask)
    bettis = [cubical_betti(level_cells(mask, n)) for n in (1, 2, 3)]
    if any(b.beta0 != 1 for b in bettis):
        raise AssertionError("connected attractor produced disconnected finite approximation")
    rows = mask_rows(mask)
    witness = first_level_intersection_witness(mask)
    witness_json = json.dumps(witness, separators=(",", ":"), sort_keys=True)
    hole_free = bettis[1].beta1 == 0
    agrees = hole_free == cert.intersection_graph_tree
    return TheoremRow(
        mask=mask,
        canonical_mask=canonical_mask(mask),
        orbit_representative=canonical_mask(mask) == mask,
        digit_count=mask.bit_count(),
        mask_top=rows[0],
        mask_middle=rows[1],
        mask_bottom=rows[2],
        beta1_k1=bettis[0].beta1,
        beta1_k2=bettis[1].beta1,
        beta1_k3=bettis[2].beta1,
        k2_beta0=bettis[1].beta0,
        k2_vertices=bettis[1].vertices,
        k2_edges=bettis[1].edges,
        k2_faces=bettis[1].faces,
        k2_euler_characteristic=bettis[1].euler_characteristic,
        one_point_intersection=cert.one_point_intersection,
        multiple_intersection_pairs=cert.multiple_intersection_pairs,
        shared_points=cert.shared_points,
        bipartite_vertices=cert.bipartite_vertices,
        bipartite_edges=cert.bipartite_edges,
        intersection_graph_tree=cert.intersection_graph_tree,
        k2_hole_free=hole_free,
        finite_detection_agrees=agrees,
        first_level_witness_json=witness_json,
    )


def theorem_rows() -> list[TheoremRow]:
    rows = []
    for mask in range(1, FULL_MASK):
        if mask.bit_count() < 2:
            continue
        if attractor_connected(mask):
            rows.append(analyze_mask(mask))
    return rows


def theorem_summary(rows: list[TheoremRow] | None = None) -> dict[str, object]:
    rows = theorem_rows() if rows is None else rows
    reps = [r for r in rows if r.orbit_representative]
    mismatches = [r.mask for r in rows if not r.finite_detection_agrees]
    raw_by_k = dict(sorted(Counter(r.digit_count for r in rows).items()))
    reps_by_k = dict(sorted(Counter(r.digit_count for r in reps).items()))
    q5 = [r for r in reps if r.digit_count == 5]
    level1_counterexamples = [
        r.mask for r in reps if (not r.intersection_graph_tree and r.beta1_k1 == 0)
    ]
    return {
        "theorem": "For connected nondegenerate proper order-3 fractal squares, pi1(K) is trivial iff pi1(K^(2)) is trivial.",
        "arithmetic": "integer/rational only",
        "connected_raw_states": len(rows),
        "connected_d4_classes": len(reps),
        "raw_by_digit_count": raw_by_k,
        "d4_classes_by_digit_count": reps_by_k,
        "dendrite_raw_states": sum(r.intersection_graph_tree for r in rows),
        "nondendrite_raw_states": sum(not r.intersection_graph_tree for r in rows),
        "dendrite_d4_classes": sum(r.intersection_graph_tree for r in reps),
        "nondendrite_d4_classes": sum(not r.intersection_graph_tree for r in reps),
        "k2_hole_free_raw_states": sum(r.k2_hole_free for r in rows),
        "k2_holey_raw_states": sum(not r.k2_hole_free for r in rows),
        "finite_detection_mismatches": len(mismatches),
        "minimum_uniform_detection_depth": 2,
        "level1_counterexample_representatives": level1_counterexamples,
        "mismatch_masks": mismatches,
        "q5_connected_d4_classes": len(q5),
        "q5_dendrite_classes": sum(r.intersection_graph_tree for r in q5),
        "q5_nondendrite_classes": sum(not r.intersection_graph_tree for r in q5),
    }


def write_results(output_dir: Path) -> dict[str, object]:
    output_dir.mkdir(parents=True, exist_ok=True)
    rows = theorem_rows()
    reps = [r for r in rows if r.orbit_representative]
    summary = theorem_summary(rows)

    fields = list(asdict(rows[0]).keys())
    for filename, data in (
        ("order3_finite_detection_raw.csv", rows),
        ("order3_finite_detection_d4.csv", reps),
    ):
        with (output_dir / filename).open("w", newline="", encoding="utf-8") as fh:
            writer = csv.DictWriter(fh, fieldnames=fields)
            writer.writeheader()
            writer.writerows(asdict(r) for r in data)

    (output_dir / "order3_theorem_summary.json").write_text(
        json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    return summary
