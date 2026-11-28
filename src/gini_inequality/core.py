"""Analytics engine for Gini Inequality.

AI-assisted economics and econometrics tooling.
Copyright (c) 2026 S M Nazmuz Sakib <sakibpedia@gmail.com>
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import math
import statistics
from typing import Any


def analyze(data: dict[str, Any]) -> dict[str, Any]:
    """Analyse the supplied economic data and return structured results."""
    incomes = sorted(float(v) for v in data["incomes"])
    n = len(incomes)
    if n < 2:
        raise ValueError("at least two incomes are required")
    total = sum(incomes)
    cumulative = 0.0
    weighted = 0.0
    for i, value in enumerate(incomes, 1):
        cumulative += value
        weighted += i * value
    gini = (2 * weighted) / (n * total) - (n + 1) / n
    top_share = sum(incomes[-max(1, n // 5):]) / total
    poverty = float(data.get("poverty_line", 0.0))
    headcount = sum(1 for v in incomes if v < poverty) / n
    return {"gini": round(gini, 4), "top_quintile_share": round(top_share, 4),
            "poverty_headcount": round(headcount, 4), "n": n}


def ai_insight(result: dict[str, Any]) -> str:
    """Return a plain-language interpretation of the analysis."""
    return (f"AI analyst: Gini is {result['gini']}, with the top quintile taking "
            f"{result['top_quintile_share']:.1%} of income.")
