"""Tests for the pure prompt builders."""

from gitsage.prompts import build_commit_prompt, build_explain_prompt, build_review_prompt


def test_commit_prompt_includes_diff():
    prompt = build_commit_prompt("my-diff-text")
    assert "my-diff-text" in prompt


def test_commit_prompt_includes_hint_when_given():
    prompt = build_commit_prompt("diff", hint="this fixes login")
    assert "this fixes login" in prompt


def test_commit_prompt_omits_hint_section_when_absent():
    prompt = build_commit_prompt("diff")
    assert "Context from the developer" not in prompt


def test_review_prompt_includes_diff():
    assert "abc-diff" in build_review_prompt("abc-diff")


def test_explain_prompt_includes_label_and_content():
    prompt = build_explain_prompt("some code", "file: main.py")
    assert "some code" in prompt
    assert "file: main.py" in prompt
