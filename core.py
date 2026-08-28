"""Finite order-3 digit grammar for fractal squares."""
from __future__ import annotations

GRID_N = 3
DIGITS: tuple[tuple[int, int], ...] = tuple(
    (x, y) for y in range(GRID_N) for x in range(GRID_N)
)
NUM_CELLS = len(DIGITS)
FULL_MASK = (1 << NUM_CELLS) - 1


def validate_mask(mask: int) -> None:
    if not isinstance(mask, int) or not (1 <= mask <= FULL_MASK):
        raise ValueError(f"mask must be an integer in [1, {FULL_MASK}]")


def digits_from_mask(mask: int) -> tuple[tuple[int, int], ...]:
    """Return selected digits (x,y), where bit x+3*y selects the digit."""
    validate_mask(mask)
    return tuple(DIGITS[i] for i in range(NUM_CELLS) if (mask >> i) & 1)


def mask_from_digits(digits: set[tuple[int, int]] | tuple[tuple[int, int], ...]) -> int:
    out = 0
    for d in digits:
        if d not in DIGITS:
            raise ValueError(f"invalid order-3 digit: {d}")
        out |= 1 << DIGITS.index(d)
    validate_mask(out)
    return out


def mask_rows(mask: int) -> tuple[str, str, str]:
    """ASCII first-level mask, top row first."""
    ds = set(digits_from_mask(mask))
    return tuple(
        "".join("#" if (x, y) in ds else "." for x in range(GRID_N))
        for y in reversed(range(GRID_N))
    )  # type: ignore[return-value]
