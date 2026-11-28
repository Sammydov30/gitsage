"""Configuration loading.

GitSage reads its settings from environment variables (or a local ``.env`` file).
This keeps secrets like your API key out of the code and out of git.
"""

from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv

# Load a .env file from the current directory if one exists. Harmless if not.
load_dotenv()

# Sensible defaults point at Groq, which has a fast, free tier.
DEFAULT_BASE_URL = "https://api.groq.com/openai/v1"
DEFAULT_MODEL = "llama-3.3-70b-versatile"


@dataclass
class Config:
    """Everything GitSage needs to talk to an AI provider."""

    api_key: str
    base_url: str
    model: str


def load_config(model: str | None = None) -> Config:
    """Build a Config from the environment.

    The API key is looked up from several common variable names so the tool
    works whether you use a GitSage-specific key or a shared Groq/OpenAI one.
    An explicit ``model`` argument (e.g. from a --model flag) wins over the env.
    """
    api_key = (
        os.getenv("GITSAGE_API_KEY")
        or os.getenv("GROQ_API_KEY")
        or os.getenv("OPENAI_API_KEY")
        or ""
    )
    base_url = os.getenv("GITSAGE_BASE_URL", DEFAULT_BASE_URL).rstrip("/")
    chosen_model = model or os.getenv("GITSAGE_MODEL", DEFAULT_MODEL)
    return Config(api_key=api_key, base_url=base_url, model=chosen_model)
