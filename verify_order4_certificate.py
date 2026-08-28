"""Standalone verifier for v0.3.1 order-4 theorem certificates.

This file intentionally imports no code from ``fractal_state_space``.  It
reconstructs the 4x4 digit universe, exact base-4 boundary intersections,
D4 symmetry, cubical topology, the level-2 breakdown counts, and the transient
homology example directly from masks.
"""
from __future__ import annotations

import csv
import json
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

N = 4
FULL = (1 << 16) - 1
TRANSIENT = 5079
SHARP = 4797
ROOT = Path(__file__).resolve().parent
RESULTS = ROOT / "results"


def digits(mask):
    return tuple((i % 4, i // 4) for i in range(16) if (mask >> i) & 1)


def mask_of(ds):
    out = 0
    for x, y in ds:
        out |= 1 << (x + 4 * y)
    return out


def transform(d, op):
    x, y = d
    return (
        (x, y), (3-y, x), (3-x, 3-y), (y, 3-x),
        (3-x, y), (x, 3-y), (y, x), (3-y, 3-x)
    )[op]


def canonical(mask):
    ds = digits(mask)
    return min(mask_of(transform(d, op) for d in ds) for op in range(8))


def one_dim(A, B):
    A, B = set(A), set(B)
    if not A or not B:
        return "empty", None
    C = A & B
    if len(C) >= 2:
        return "multiple", None
    junctions = set()
    for p in range(3):
        if p in A and 3 in A and p+1 in B and 0 in B:
            junctions.add(Fraction(p+1, 4))
        if p in B and 3 in B and p+1 in A and 0 in A:
            junctions.add(Fraction(p+1, 4))
    if len(C) == 1:
        if junctions:
            return "multiple", None
        return "single", Fraction(next(iter(C)), 3)
    if len(junctions) == 0:
        return "empty", None
    if len(junctions) == 1:
        return "single", next(iter(junctions))
    return "multiple", None


def boundary(mask):
    D = set(digits(mask))
    h = one_dim({y for x,y in D if x == 3}, {y for x,y in D if x == 0})
    v = one_dim({x for x,y in D if y == 3}, {x for x,y in D if y == 0})
    return h, v


def piece_hit(mask, d, e, bd):
    dx, dy = e[0]-d[0], e[1]-d[1]
    if dx < 0 or (dx == 0 and dy < 0):
        d, e = e, d
        dx, dy = -dx, -dy
    D = set(digits(mask))
    h, v = bd
    if abs(dx) > 1 or abs(dy) > 1:
        return "empty", None
    if (dx,dy) == (1,0):
        if h[0] == "single":
            return "single", (Fraction(d[0]+1,4), Fraction(d[1],4)+h[1]/4)
        return h[0], None
    if (dx,dy) == (0,1):
        if v[0] == "single":
            return "single", (Fraction(d[0],4)+v[1]/4, Fraction(d[1]+1,4))
        return v[0], None
    if (dx,dy) == (1,1):
        return ("single", (Fraction(d[0]+1,4), Fraction(d[1]+1,4))) if (3,3) in D and (0,0) in D else ("empty",None)
    if (dx,dy) == (1,-1):
        return ("single", (Fraction(d[0]+1,4), Fraction(d[1],4))) if (3,0) in D and (0,3) in D else ("empty",None)
    return "empty", None


def graph_connected(n, edges):
    if n == 0:
        return False
    adj = [set() for _ in range(n)]
    for a,b in edges:
        adj[a].add(b); adj[b].add(a)
    seen={0}; stack=[0]
    while stack:
        a=stack.pop()
        for b in adj[a]:
            if b not in seen:
                seen.add(b); stack.append(b)
    return len(seen) == n


def certificate(mask):
    D = digits(mask); idx={d:i for i,d in enumerate(D)}; bd=boundary(mask)
    singles=[]; multiples=[]
    for i,d in enumerate(D):
        for dx,dy in ((1,0),(0,1),(1,1),(1,-1)):
            e=(d[0]+dx,d[1]+dy)
            if e not in idx: continue
            kind,p=piece_hit(mask,d,e,bd)
            if kind == "single": singles.append((i,idx[e],p))
            elif kind == "multiple": multiples.append((i,idx[e]))
    conn=graph_connected(len(D), [(a,b) for a,b,_ in singles]+multiples)
    dend=False
    if conn and not multiples:
        inc=defaultdict(set)
        for a,b,p in singles: inc[p].update((a,b))
        white=len(D); bedges=[]
        for bi,p in enumerate(sorted(inc), start=white):
            for a in inc[p]: bedges.append((a,bi))
        nv=white+len(inc)
        dend=graph_connected(nv,bedges) and len(bedges)==nv-1
    return conn,dend,len(multiples),bd


def cells(mask, depth):
    D=digits(mask); C={(0,0)}
    for _ in range(depth):
        C={(4*x+dx,4*y+dy) for x,y in C for dx,dy in D}
    return C


def betti(C):
    V=set(); E=set()
    for x,y in C:
        V.update(((x,y),(x+1,y),(x,y+1),(x+1,y+1)))
        E.update((((x,y),(x+1,y)),((x,y+1),(x+1,y+1)),((x,y),(x,y+1)),((x+1,y),(x+1,y+1))))
    rem=set(C); b0=0
    while rem:
        b0+=1; s=rem.pop(); stack=[s]
        while stack:
            x,y=stack.pop()
            for dx in (-1,0,1):
                for dy in (-1,0,1):
                    if dx==dy==0: continue
                    q=(x+dx,y+dy)
                    if q in rem:
                        rem.remove(q); stack.append(q)
    chi=len(V)-len(E)+len(C)
    return b0,b0-chi,len(V),len(E),len(C),chi


def enumerate_order4():
    connected=[]
    mismatches=[]
    for mask in range(1,FULL):
        if mask.bit_count() < 2: continue
        conn,dend,mults,bd=certificate(mask)
        if not conn: continue
        b1_2=betti(cells(mask,2))[1]
        connected.append((mask,dend,b1_2,mults,bd))
        if dend != (b1_2 == 0):
            b1_1=betti(cells(mask,1))[1]
            b1_3=betti(cells(mask,3))[1] if (not dend and b1_2 == 0) else None
            typ="dendrite_with_level2_holes" if dend else "nontrivial_limit_with_level2_hole_free"
            mismatches.append((mask,canonical(mask),dend,b1_1,b1_2,b1_3,typ))
    return connected,mismatches


def verify_transient():
    conn,dend,mults,bd=certificate(TRANSIENT)
    assert conn and dend and mults == 0
    assert bd == (("single", Fraction(1,3)), ("single", Fraction(0,1)))
    for n in range(1,6):
        b=betti(cells(TRANSIENT,n))
        assert b[0] == 1
        assert b[1] == 9**(n-1)
        assert b[2] == 17*9**(n-1)+2
        assert b[3] == 3*9**n+1
        assert b[4] == 9**n
        assert b[5] == 1-9**(n-1)
    data=json.loads((RESULTS/"order4_transient_homology.json").read_text())
    assert data["mask"] == TRANSIENT
    for row in data["betti"][:5]:
        n=row["depth"]
        b=betti(cells(TRANSIENT,n))
        assert row["beta1"] == b[1] == 9**(n-1)
    print("PASS transient-homology theorem: dendrite and exact beta1=9^(n-1) through depth 5")


def verify_breakdown():
    connected,mismatches=enumerate_order4()
    reps={canonical(m): (m,d,b,mul,bd) for m,d,b,mul,bd in connected}
    mismatch_reps={canonical(r[0]) for r in mismatches}
    delayed=[r for r in mismatches if r[6] == "nontrivial_limit_with_level2_hole_free"]
    false=[r for r in mismatches if r[6] == "dendrite_with_level2_holes"]
    assert len(connected) == 10877
    assert len(reps) == 1439
    assert sum(d for _,d,_,_,_ in connected) == 522
    assert sum(v[1] for v in reps.values()) == 70
    assert len(mismatches) == 376
    assert len(mismatch_reps) == 49
    assert len(delayed) == 128 and len({r[1] for r in delayed}) == 16
    assert len(false) == 248 and len({r[1] for r in false}) == 33
    assert all((r[5] or 0) > 0 for r in delayed)
    sharp=next(r for r in mismatches if r[0] == SHARP)
    assert sharp[2] is False and sharp[3:6] == (0,0,2)

    summary=json.loads((RESULTS/"order4_breakdown_summary.json").read_text())
    assert summary["connected_raw_states"] == 10877
    assert summary["connected_d4_classes"] == 1439
    assert summary["level2_mismatch_raw_states"] == 376
    assert summary["level2_mismatch_d4_classes"] == 49
    assert summary["delayed_nontrivial_d4_classes"] == 16
    assert summary["false_hole_dendrite_d4_classes"] == 33

    with (RESULTS/"order4_level2_breakdown_raw.csv").open(newline="",encoding="utf-8") as fh:
        csv_rows=list(csv.DictReader(fh))
    assert len(csv_rows) == 376
    assert {int(r["mask"]) for r in csv_rows} == {r[0] for r in mismatches}
    print("PASS order-4 exhaustive breakdown: 10877 connected, 376 mismatches, 49 D4 classes")


def main():
    verify_transient()
    verify_breakdown()
    print("PASS standalone order-4 certificate")


if __name__ == "__main__":
    main()
