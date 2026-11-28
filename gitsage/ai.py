"""The AI client — a thin wrapper around an OpenAI-compatible chat API.

Same idea as the Aria web app, but in Python with ``requests``. One function,
``chat()``, sends a system + user prompt and returns the model's text reply.
"""

from __future__ import annotations

import requests

from .config import Config


class AIError(Exception):
    """Raised for any problem talking to the AI provider (shown to the user)."""


def chat(config: Config, system: str, user: str, temperature: float = 0.3) -> str:
    """Send one request to the chat-completions endpoint and return the reply.

    A low temperature (0.3) keeps commit messages and reviews focused and
    deterministic rather than creative.
    """
    if not config.api_key:
        raise AIError(
            "No API key found. Set GITSAGE_API_KEY (or GROQ_API_KEY) in your "
            "environment or a .env file. See the README."
        )

    try:
        response = requests.post(
            f"{config.base_url}/chat/completions",
            headers={
                "Authorization": f"Bearer {config.api_key}",
                "Content-Type": "application/json",
            },
            json={
                "model": config.model,
                "messages": [
                    {"role": "system", "content": system},
                    {"role": "user", "content": user},
                ],
                "temperature": temperature,
            },
            timeout=60,
        )
    except requests.RequestException as exc:
        raise AIError(f"Network error: {exc}") from exc

    if response.status_code != 200:
        detail = response.text
        try:
            detail = response.json()["error"]["message"]
        except (ValueError, KeyError, TypeError):
            pass
        raise AIError(f"API error ({response.status_code}): {detail}")

    try:
        return response.json()["choices"][0]["message"]["content"].strip()
    except (ValueError, KeyError, IndexError) as exc:
        raise AIError("Unexpected response format from the AI provider.") from exc
