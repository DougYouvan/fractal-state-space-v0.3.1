from collections import Counter
from fractions import Fraction

from fractal_state_space.order3_theorem import theorem_rows, theorem_summary
from fractal_state_space.symmetry import canonical_mask, transform_mask
from fractal_state_space.topology import (
    attractor_connected,
    cubical_betti,
    dendrite_certificate,
    level_cells,
    ternary_digit_set_intersection,
)


def test_ternary_intersection_classifier():
    assert ternary_digit_set_intersection({0}, {0}).point == 0
    assert ternary_digit_set_intersection({1}, {1}).point == Fraction(1, 2)
    assert ternary_digit_set_intersection({2}, {2}).point == 1
    assert ternary_digit_set_intersection({0, 2}, {0, 1}).kind == "multiple"
    assert ternary_digit_set_intersection({0, 2}, {1}).kind == "empty"


def test_exact_connected_universe_counts():
    rows = theorem_rows()
    assert len(rows) == 137
    assert Counter(r.digit_count for r in rows) == {3: 8, 5: 22, 6: 62, 7: 36, 8: 9}
    reps = [r for r in rows if r.orbit_representative]
    assert len(reps) == 30
    assert Counter(r.digit_count for r in reps) == {3: 3, 5: 6, 6: 10, 7: 8, 8: 3}


def test_order3_finite_detection_has_zero_mismatches():
    rows = theorem_rows()
    assert all(r.finite_detection_agrees for r in rows)
    assert sum(r.k2_hole_free for r in rows) == 18
    assert sum(r.intersection_graph_tree for r in rows) == 18
    reps = [r for r in rows if r.orbit_representative]
    assert sum(r.intersection_graph_tree for r in reps) == 7


def test_q5_crosscheck_four_dendrites_two_loop_bearing_classes():
    reps = [r for r in theorem_rows() if r.orbit_representative and r.digit_count == 5]
    assert len(reps) == 6
    assert sum(r.intersection_graph_tree for r in reps) == 4
    assert sum(not r.intersection_graph_tree for r in reps) == 2


def test_connected_representatives_are_connected_at_levels_1_to_3():
    for row in theorem_rows():
        assert attractor_connected(row.mask)
        for depth in (1, 2, 3):
            assert cubical_betti(level_cells(row.mask, depth)).beta0 == 1


def test_certificate_is_d4_invariant():
    for row in theorem_rows():
        base = dendrite_certificate(row.mask).intersection_graph_tree
        b1 = cubical_betti(level_cells(row.mask, 2)).beta1
        for op in range(8):
            m = transform_mask(row.mask, op)
            assert canonical_mask(m) == row.canonical_mask
            assert dendrite_certificate(m).intersection_graph_tree == base
            assert cubical_betti(level_cells(m, 2)).beta1 == b1


def test_summary_is_exact_and_self_consistent():
    s = theorem_summary()
    assert s["connected_raw_states"] == 137
    assert s["connected_d4_classes"] == 30
    assert s["dendrite_raw_states"] == 18
    assert s["nondendrite_raw_states"] == 119
    assert s["finite_detection_mismatches"] == 0
    assert s["q5_connected_d4_classes"] == 6
    assert s["q5_dendrite_classes"] == 4
    assert s["q5_nondendrite_classes"] == 2


def test_exact_connectedness_matches_independent_third_approximation():
    from fractal_state_space.core import FULL_MASK
    for mask in range(1, FULL_MASK):
        if mask.bit_count() < 2:
            continue
        exact = attractor_connected(mask)
        k3_connected = cubical_betti(level_cells(mask, 3)).beta0 == 1
        assert exact == k3_connected


def test_level_two_is_minimum_uniform_detection_depth():
    reps = [r for r in theorem_rows() if r.orbit_representative]
    counterexamples = [
        r for r in reps if (not r.intersection_graph_tree and r.beta1_k1 == 0)
    ]
    assert counterexamples
    assert any(r.mask == 79 for r in counterexamples)
    assert all(r.finite_detection_agrees for r in reps)


def test_k2_full_integer_witness_is_self_consistent():
    for row in theorem_rows():
        b = cubical_betti(level_cells(row.mask, 2))
        assert row.k2_beta0 == b.beta0 == 1
        assert row.beta1_k2 == b.beta1
        assert row.k2_vertices == b.vertices
        assert row.k2_edges == b.edges
        assert row.k2_faces == b.faces == row.digit_count ** 2
        assert row.k2_euler_characteristic == b.euler_characteristic
