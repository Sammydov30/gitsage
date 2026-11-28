"""Tests for the pure helpers in git_utils (no git or network needed)."""

from gitsage.git_utils import truncate_diff


def test_short_diff_is_unchanged():
    diff = "diff --git a/x b/x\n+hello"
    assert truncate_diff(diff) == diff


def test_long_diff_is_truncated():
    diff = "x" * 20000
    result = truncate_diff(diff, max_chars=1000)
    assert len(result) < len(diff)
    assert result.startswith("x" * 1000)
    assert "truncated" in result


def test_boundary_exactly_max_is_unchanged():
    diff = "y" * 500
    assert truncate_diff(diff, max_chars=500) == diff
