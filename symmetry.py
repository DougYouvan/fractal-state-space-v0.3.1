"""Exact D4 action on order-3 digit masks."""
from __future__ import annotations

from .core import DIGITS, digits_from_mask, mask_from_digits


def transform_digit(digit: tuple[int, int], op: int) -> tuple[int, int]:
    if op not in range(8):
        raise ValueError("op must be in range(8)")
    x, y = digit
    return (
        (x, y),
        (2 - y, x),
        (2 - x, 2 - y),
        (y, 2 - x),
        (2 - x, y),
        (x, 2 - y),
        (y, x),
        (2 - y, 2 - x),
    )[op]


def transform_mask(mask: int, op: int) -> int:
    return mask_from_digits({transform_digit(d, op) for d in digits_from_mask(mask)})


def orbit(mask: int) -> tuple[int, ...]:
    return tuple(sorted({transform_mask(mask, op) for op in range(8)}))


def canonical_mask(mask: int) -> int:
    return min(orbit(mask))
