from fractal_state_space.order4_novelty import (
    TRANSIENT_MASK,
    SHARPNESS_MASK,
    cubical_betti,
    finite_cover_intersections,
    first_level_certificate,
    level_cells,
    order4_breakdown_summary,
    transient_betti_formula,
    transient_overlap_tree_edges,
)


def test_transient_limit_dendrite_certificate():
    cert = first_level_certificate(TRANSIENT_MASK)
    assert cert["connected"] is True
    assert cert["dendrite"] is True
    assert cert["multiple_intersection_pairs"] == 0
    assert cert["bipartite_vertices"] == 17
    assert cert["bipartite_edges"] == 16


def test_transient_exact_betti_formula_through_depth_five():
    for n in range(1, 6):
        b = cubical_betti(level_cells(TRANSIENT_MASK, n))
        assert b.beta0 == 1
        assert b.beta1 == transient_betti_formula(n)
        assert b.faces == 9**n
        assert b.edges == 3 * 9**n + 1
        assert b.vertices == 17 * 9 ** (n - 1) + 2
        assert b.euler_characteristic == 1 - 9 ** (n - 1)


def test_transient_finite_cover_is_tree_of_single_edges():
    expected = {frozenset(edge) for edge in transient_overlap_tree_edges()}
    for n in (1, 2, 3):
        hits = finite_cover_intersections(TRANSIENT_MASK, n)
        assert len(hits) == 8
        got = {frozenset((tuple(h["a"]), tuple(h["b"]))) for h in hits}
        assert got == expected
        assert all((h["vertices"], h["edges"], h["faces"]) == (2, 1, 0) for h in hits)


def test_explicit_level2_sharpness_witness():
    cert = first_level_certificate(SHARPNESS_MASK)
    assert cert["connected"] is True
    assert cert["dendrite"] is False
    assert cert["multiple_intersection_pairs"] == 2
    assert cubical_betti(level_cells(SHARPNESS_MASK, 1)).beta1 == 0
    assert cubical_betti(level_cells(SHARPNESS_MASK, 2)).beta1 == 0
    assert cubical_betti(level_cells(SHARPNESS_MASK, 3)).beta1 == 2


def test_complete_order4_breakdown_counts():
    summary = order4_breakdown_summary()
    assert summary["connected_raw_states"] == 10877
    assert summary["connected_d4_classes"] == 1439
    assert summary["dendrite_raw_states"] == 522
    assert summary["dendrite_d4_classes"] == 70
    assert summary["level2_mismatch_raw_states"] == 376
    assert summary["level2_mismatch_d4_classes"] == 49
    assert summary["delayed_nontrivial_raw_states"] == 128
    assert summary["delayed_nontrivial_d4_classes"] == 16
    assert summary["false_hole_dendrite_raw_states"] == 248
    assert summary["false_hole_dendrite_d4_classes"] == 33
    assert summary["all_delayed_have_beta1_k3_positive"] is True
