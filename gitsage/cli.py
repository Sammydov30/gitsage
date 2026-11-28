"""The GitSage command-line interface.

Built with Typer (commands from type-hinted functions) and Rich (pretty output).
Run ``gitsage --help`` to see the commands.
"""

from pathlib import Path
from typing import Optional

import typer
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel

from . import git_utils, prompts
from .ai import AIError, chat
from .config import load_config

app = typer.Typer(
    help="GitSage — AI commit messages, code reviews, and explanations from your terminal.",
    add_completion=False,
    no_args_is_help=True,
)
console = Console()


def _fail(message: str) -> "typer.NoReturn":
    """Print an error in red and exit with a non-zero status."""
    console.print(f"[bold red]✗[/] {message}")
    raise typer.Exit(code=1)


def _require_repo() -> None:
    if not git_utils.is_git_repo():
        _fail("This isn't a git repository. Run GitSage inside one.")


@app.command()
def commit(
    apply: bool = typer.Option(
        False, "--apply", "-a", help="Create the commit using the generated message."
    ),
    hint: Optional[str] = typer.Option(
        None, "--hint", help="Optional context to guide the message."
    ),
    model: Optional[str] = typer.Option(
        None, "--model", help="Override the AI model for this run."
    ),
) -> None:
    """Generate a Conventional Commits message from your STAGED changes."""
    _require_repo()
    try:
        diff = git_utils.staged_diff()
    except git_utils.GitError as exc:
        _fail(str(exc))

    if not diff.strip():
        _fail("No staged changes. Stage files first with `git add`.")

    config = load_config(model)
    try:
        with console.status("[cyan]Writing commit message…[/]", spinner="dots"):
            message = chat(
                config,
                prompts.COMMIT_SYSTEM,
                prompts.build_commit_prompt(git_utils.truncate_diff(diff), hint),
            )
    except AIError as exc:
        _fail(str(exc))

    console.print(Panel(message, title="Suggested commit", border_style="green"))

    if apply:
        try:
            git_utils.commit(message)
        except git_utils.GitError as exc:
            _fail(str(exc))
        console.print("[bold green]✓[/] Commit created.")
    else:
        console.print("[dim]Re-run with --apply to commit, or copy the message above.[/]")


@app.command()
def review(
    model: Optional[str] = typer.Option(None, "--model", help="Override the AI model."),
) -> None:
    """AI code review of your STAGED changes before you commit."""
    _require_repo()
    try:
        diff = git_utils.staged_diff()
    except git_utils.GitError as exc:
        _fail(str(exc))

    if not diff.strip():
        _fail("No staged changes to review. Stage files first with `git add`.")

    config = load_config(model)
    try:
        with console.status("[cyan]Reviewing changes…[/]", spinner="dots"):
            result = chat(
                config,
                prompts.REVIEW_SYSTEM,
                prompts.build_review_prompt(git_utils.truncate_diff(diff)),
            )
    except AIError as exc:
        _fail(str(exc))

    console.print(Panel(Markdown(result), title="Code review", border_style="magenta"))


@app.command()
def explain(
    path: Optional[str] = typer.Argument(
        None, help="A file to explain. If omitted, explains your current diff."
    ),
    model: Optional[str] = typer.Option(None, "--model", help="Override the AI model."),
) -> None:
    """Explain a FILE, or your current changes, in plain English."""
    if path:
        file = Path(path)
        if not file.is_file():
            _fail(f"File not found: {path}")
        content = file.read_text(encoding="utf-8", errors="replace")
        label = f"file: {path}"
    else:
        _require_repo()
        try:
            content = git_utils.staged_diff() or git_utils.unstaged_diff()
        except git_utils.GitError as exc:
            _fail(str(exc))
        if not content.strip():
            _fail("Nothing to explain: no file given and no changes found.")
        label = "current git diff"

    config = load_config(model)
    try:
        with console.status("[cyan]Reading and explaining…[/]", spinner="dots"):
            result = chat(
                config,
                prompts.EXPLAIN_SYSTEM,
                prompts.build_explain_prompt(git_utils.truncate_diff(content), label),
            )
    except AIError as exc:
        _fail(str(exc))

    console.print(Panel(Markdown(result), title=f"Explanation — {label}", border_style="cyan"))


def main() -> None:
    """Entry point referenced by the ``gitsage`` console script."""
    app()


if __name__ == "__main__":
    main()
