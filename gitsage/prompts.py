"""Prompt templates for each command.

Separating prompts from logic keeps them easy to read, tweak, and test.
Each ``build_*`` function is pure: given the same input it returns the same
string, with no side effects.
"""

from __future__ import annotations

# --- commit -----------------------------------------------------------------
COMMIT_SYSTEM = (
    "You are an expert software engineer who writes excellent git commit "
    "messages following the Conventional Commits specification.\n"
    "Rules:\n"
    "- First line: a type (feat, fix, docs, refactor, test, chore, perf, build, "
    "ci), an optional scope in parentheses, a colon, then an imperative summary "
    "no longer than 72 characters. Example: 'feat(auth): add password reset'.\n"
    "- Then a blank line, then a short body of bullet points explaining what "
    "changed and why.\n"
    "- Output ONLY the raw commit message. No code fences, no preamble, no "
    "explanation."
)


def build_commit_prompt(diff: str, hint: str | None = None) -> str:
    extra = f"\nContext from the developer: {hint}\n" if hint else ""
    return (
        "Write a Conventional Commits message for the following staged changes."
        f"{extra}\n\nSTAGED DIFF:\n{diff}"
    )


# --- review -----------------------------------------------------------------
REVIEW_SYSTEM = (
    "You are a meticulous senior engineer performing a focused code review.\n"
    "Review the diff for real problems only: bugs, security issues, missing "
    "error handling, edge cases, and clear anti-patterns. Ignore pure style "
    "nits.\n"
    "Respond in concise Markdown. For each issue give: a short title, the file "
    "if identifiable, why it matters, and a suggested fix. If the change looks "
    "solid, say so briefly."
)


def build_review_prompt(diff: str) -> str:
    return f"Review these staged changes:\n\n{diff}"


# --- explain ----------------------------------------------------------------
EXPLAIN_SYSTEM = (
    "You explain code to developers in clear, plain English. Describe what the "
    "code does, its main pieces, and how they fit together. Be concise and use "
    "short Markdown sections or bullet points. Avoid restating every line."
)


def build_explain_prompt(content: str, label: str) -> str:
    return f"Explain the following ({label}):\n\n{content}"
