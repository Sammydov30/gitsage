# 🔮 GitSage

[![CI](https://github.com/Sammydov30/gitsage/actions/workflows/ci.yml/badge.svg)](https://github.com/Sammydov30/gitsage/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776ab)
![License](https://img.shields.io/badge/License-MIT-green)

**AI-powered git commit messages, code reviews, and explanations — right from your terminal.**

GitSage reads your git changes and uses an LLM to help you commit better and
faster. Built with **Python**, [Typer](https://typer.tiangolo.com/) for the CLI,
and [Rich](https://rich.readthedocs.io/) for beautiful output.

```
$ gitsage commit
╭──────────────────── Suggested commit ─────────────────────╮
│ feat(auth): add password reset flow                       │
│                                                           │
│ - add POST /auth/reset endpoint and email token           │
│ - validate token expiry before allowing a new password    │
╰───────────────────────────────────────────────────────────╯
```

## ✨ Commands

| Command | What it does |
| ------------------- | ------------------------------------------------------ |
| `gitsage commit`    | Write a Conventional Commits message from staged changes |
| `gitsage commit -a` | …and create the commit for you                         |
| `gitsage review`    | AI code review of your staged changes before committing |
| `gitsage explain`   | Explain your current diff in plain English             |
| `gitsage explain path/to/file.py` | Explain any file                         |

## 🚀 Install

```bash
# clone, then from the project folder:
pip install -e .
```

This adds a `gitsage` command to your shell.

## 🔑 Setup (one time)

Get a free API key from **https://console.groq.com/keys**, then either export it:

```bash
export GITSAGE_API_KEY="your_key_here"
```

…or copy `.env.example` to `.env` and put it there (`.env` is gitignored).

## 🧑‍💻 Usage

```bash
git add .
gitsage commit          # suggest a message
gitsage commit --apply  # suggest AND commit
gitsage review          # review staged changes
gitsage explain app.py  # explain a file
```

Override the model per run with `--model`, e.g. `gitsage commit --model gpt-4o-mini`.

## 🧩 How It Works

```
cli.py      ← Typer commands + Rich output (the user-facing layer)
  ├── git_utils.py   ← runs `git diff` / `git commit` via subprocess
  ├── prompts.py     ← the AI instructions for each command (pure functions)
  ├── ai.py          ← sends prompts to an OpenAI-compatible API
  └── config.py      ← loads your key + model from env / .env
```

The design keeps each concern in its own small module, and the pure functions
(`truncate_diff`, the prompt builders, config loading) are covered by unit tests.

## 🧪 Development

```bash
pip install -e ".[dev]"
ruff check .   # lint
pytest -q      # run tests
```

Works with any **OpenAI-compatible** API (Groq, OpenAI, OpenRouter, local models).

## 📄 License

MIT
