"""Dry-basis mass-balance closure for composition records.

ChemField rule: a composition record must close to 100 wt% (dry basis,
including LOI/moisture/residual terms) before any derived quantity —
such as an enrichment factor — may be computed from it.
"""

from __future__ import annotations

from collections.abc import Mapping

#: Default closure tolerance, in weight percent.
DEFAULT_TOLERANCE_WT_PCT = 0.5


def closure(composition: Mapping[str, float]) -> float:
    """Return the closure sum (wt%) of a composition record.

    ``composition`` maps component names (oxides, trace elements, LOI,
    moisture, residual) to their values in weight percent. Values must be
    finite and non-negative.
    """
    total = 0.0
    for name, value in composition.items():
        v = float(value)
        if v < 0.0 or v != v or v in (float("inf"),):
            raise ValueError(f"component {name!r} has invalid value {value!r}")
        total += v
    return total


def is_closed(
    composition: Mapping[str, float],
    tolerance_wt_pct: float = DEFAULT_TOLERANCE_WT_PCT,
) -> bool:
    """True if the record closes to 100 wt% within ``tolerance_wt_pct``."""
    return abs(closure(composition) - 100.0) <= tolerance_wt_pct
