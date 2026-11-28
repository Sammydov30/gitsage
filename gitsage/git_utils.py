"""Helpers that shell out to ``git`` via subprocess.

We keep every git interaction here so the rest of the code never calls
subprocess directly. ``truncate_diff`` is a pure function (easy to unit-test).
"""

from __future__ import annotations

import subprocess


class GitError(Exception):
    """Raised when a git command fails or git isn't available."""


def _run(args: list[str]) -> str:
    """Run ``git <args>`` and return stdout, raising GitError on failure."""
    try:
        result = subprocess.run(
            ["git", *args],
            capture_output=True,
            text=True,
            check=False,  # we inspect returncode ourselves below
        )
    except FileNotFoundError as exc:
        raise GitError("git is not installed or not on your PATH.") from exc

    if result.returncode != 0:
        raise GitError(result.stderr.strip() or "git command failed.")
    return result.stdout


def is_git_repo() -> bool:
    """True if the current directory is inside a git working tree."""
    try:
        _run(["rev-parse", "--is-inside-work-tree"])
        return True
    except GitError:
        return False


def staged_diff() -> str:
    """The diff of changes that have been ``git add``-ed (ready to commit)."""
    return _run(["diff", "--cached"])


def unstaged_diff() -> str:
    """The diff of changes not yet staged."""
    return _run(["diff"])


def commit(message: str) -> None:
    """Create a commit with the given message."""
    _run(["commit", "-m", message])


def truncate_diff(diff: str, max_chars: int = 12000) -> str:
    """Trim a very large diff so we don't exceed the model's context window.

    Pure function: no side effects, which makes it trivial to unit-test.
    """
    if len(diff) <= max_chars:
        return diff
    return diff[:max_chars] + "\n\n…[diff truncated for length]…"
