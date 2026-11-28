"""Tests for configuration loading via environment variables."""

from gitsage.config import DEFAULT_BASE_URL, DEFAULT_MODEL, load_config


def test_defaults_when_env_empty(monkeypatch):
    for var in ("GITSAGE_API_KEY", "GROQ_API_KEY", "OPENAI_API_KEY",
                "GITSAGE_BASE_URL", "GITSAGE_MODEL"):
        monkeypatch.delenv(var, raising=False)

    config = load_config()
    assert config.api_key == ""
    assert config.base_url == DEFAULT_BASE_URL
    assert config.model == DEFAULT_MODEL


def test_reads_api_key_from_env(monkeypatch):
    monkeypatch.setenv("GITSAGE_API_KEY", "secret-123")
    assert load_config().api_key == "secret-123"


def test_explicit_model_overrides_env(monkeypatch):
    monkeypatch.setenv("GITSAGE_MODEL", "from-env")
    assert load_config(model="from-flag").model == "from-flag"


def test_base_url_trailing_slash_is_stripped(monkeypatch):
    monkeypatch.setenv("GITSAGE_BASE_URL", "https://example.com/v1/")
    assert load_config().base_url == "https://example.com/v1"
