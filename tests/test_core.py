"""Tests for Gini Inequality.

Copyright (c) 2026 S M Nazmuz Sakib <sakibpedia@gmail.com>
SPDX-License-Identifier: MIT
"""

from gini_inequality.core import ai_insight, analyze

SAMPLE = {'incomes': [10, 20, 30, 40, 50, 60, 200], 'poverty_line': 25}


def test_analyze_returns_a_dictionary():
    result = analyze(SAMPLE)
    assert isinstance(result, dict)
    assert result


def test_insight_is_readable():
    result = analyze(SAMPLE)
    insight = ai_insight(result)
    assert "AI analyst" in insight
    assert len(insight) > 20
