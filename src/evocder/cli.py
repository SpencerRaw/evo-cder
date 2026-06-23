"""
CLI entry point for evo-CDer.

Usage:
    evocder                  # interactive mode (TUI by default)
    evocder -q "query"       # single-shot mode
    evocder --ui webui       # launch Streamlit WebUI
    evocder config           # show current config
    evocder config set KEY VAL  # set config value
    evocder onboard          # interactive setup wizard
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Optional

import typer
from rich.console import Console
from rich.table import Table

from evocder import __version__
from evocder.banner import render_banner
from evocder.config import AppConfig, load_config

app = typer.Typer(
    name="evocder",
    help="evo-CDer: Self-Evolving AI Scientist for Carbon Dots Research",
    add_completion=False,
    invoke_without_command=True,
)

console = Console()


def _show_banner():
    """Show the startup banner once."""
    render_banner(console)
    console.print()


@app.callback(invoke_without_command=True)
def main(
    ctx: typer.Context,
    query: Optional[str] = typer.Option(
        None, "-q", "--query", help="Single-shot query mode"
    ),
    ui: str = typer.Option(
        "tui", "--ui", help="UI mode: tui, cli, webui"
    ),
    workdir: Optional[str] = typer.Option(
        None, "--workdir", "-w", help="Working directory"
    ),
    config_path: Optional[str] = typer.Option(
        None, "--config", "-c", help="Path to config.yaml"
    ),
    verbose: bool = typer.Option(
        False, "--verbose", "-v", help="Verbose output"
    ),
    show_version: bool = typer.Option(
        False, "--version", help="Show version and exit"
    ),
):
    """evo-CDer — Self-Evolving AI Scientist for Carbon Dots Research."""
    if show_version:
        console.print(f"[bold]evo-CDer[/bold] v{__version__}")
        console.print("Self-Evolving AI Scientist for Carbon Dots Research")
        console.print("https://github.com/SpencerRaw/evo-cder")
        return

    if ctx.invoked_subcommand is not None:
        return

    if workdir:
        import os
        os.chdir(workdir)

    cfg = load_config(config_path)

    if ui == "webui":
        _launch_webui(cfg)
        return

    # Show banner
    _show_banner()

    if query:
        _run_single_shot(query, cfg)
    else:
        _run_interactive(cfg)


@app.command()
def onboard():
    """Interactive setup wizard for first-time configuration."""
    _show_banner()
    console.print("[bold yellow]🚀 Welcome to evo-CDer![/bold yellow]")
    console.print()
    console.print("Let's set up your configuration.\n")

    import questionary

    # LLM provider
    provider = questionary.select(
        "Choose LLM provider:",
        choices=["openrouter", "anthropic", "openai", "deepseek", "google", "local"],
    ).ask()

    if not provider:
        console.print("[red]Setup cancelled.[/red]")
        return

    console.print()

    # Model
    model_suggestions = {
        "openrouter": "anthropic/claude-sonnet-4",
        "anthropic": "claude-sonnet-4",
        "openai": "gpt-4o",
        "deepseek": "deepseek-chat",
        "google": "gemini-2.5-flash",
        "local": "llama3",
    }
    model = questionary.text(
        "Model name:",
        default=model_suggestions.get(provider, ""),
    ).ask()

    if not model:
        console.print("[red]Setup cancelled.[/red]")
        return

    console.print()

    # API key
    api_key = questionary.password("API key (leave empty to skip):").ask()
    console.print()

    # Search engine
    search_engine = questionary.select(
        "Literature search engine:",
        choices=["tavily", "semantic_scholar", "pubmed", "custom"],
    ).ask()

    if not search_engine:
        console.print("[red]Setup cancelled.[/red]")
        return

    console.print()

    search_api_key = None
    if search_engine != "custom":
        search_api_key = questionary.password(
            f"API key for {search_engine} (leave empty to skip):"
        ).ask()
        console.print()

    # CD database path
    cd_db_path = questionary.text(
        "Path to Carbon Dots database (leave empty to skip):",
        default="",
    ).ask()
    console.print()

    # Build config
    config = AppConfig(
        llm=AppConfig.model_fields["llm"].default.copy(),
        search=AppConfig.model_fields["search"].default.copy(),
    )
    config.llm.provider = provider
    config.llm.model = model
    if api_key:
        config.llm.api_key = api_key
    config.search.engine = search_engine
    if search_api_key:
        config.search.api_key = search_api_key
    if cd_db_path:
        config.search.cd_database_path = cd_db_path

    # Save
    config.ensure_dirs()
    import yaml
    from evocder.config import DEFAULT_CONFIG_PATH

    with open(DEFAULT_CONFIG_PATH, "w") as f:
        yaml.dump(config.model_dump(), f, default_flow_style=False, allow_unicode=True)

    console.print(f"[green]✅ Configuration saved to {DEFAULT_CONFIG_PATH}[/green]")
    console.print()
    console.print("[bold]You're all set! Run [cyan]evocder[/cyan] to start.[/bold]")


@app.command()
def config(
    key: Optional[str] = typer.Argument(None, help="Config key to show/set"),
    value: Optional[str] = typer.Argument(None, help="Value to set"),
    show_all: bool = typer.Option(False, "--all", "-a", help="Show full config"),
):
    """View or modify configuration."""
    cfg = load_config()

    if key and value:
        # Set config value
        import yaml
        from evocder.config import DEFAULT_CONFIG_PATH

        # Navigate nested keys
        parts = key.split(".")
        target = cfg
        for part in parts[:-1]:
            target = getattr(target, part)
        setattr(target, parts[-1], type(getattr(target, parts[-1]))(value))

        cfg.ensure_dirs()
        with open(DEFAULT_CONFIG_PATH, "w") as f:
            yaml.dump(cfg.model_dump(), f, default_flow_style=False, allow_unicode=True)
        console.print(f"[green]✅ Set {key} = {value}[/green]")
        return

    if show_all:
        import json
        console.print_json(json.dumps(cfg.model_dump()))
        return

    # Show config summary
    table = Table(title="evo-CDer Configuration")
    table.add_column("Key", style="cyan")
    table.add_column("Value", style="white")

    table.add_row("llm.provider", cfg.llm.provider)
    table.add_row("llm.model", cfg.llm.model)
    table.add_row("llm.api_key", "****" if cfg.llm.api_key else "(not set)")
    table.add_row("search.engine", cfg.search.engine)
    table.add_row("search.cd_database_path", cfg.search.cd_database_path or "(not set)")
    table.add_row("verbose", str(cfg.verbose))
    table.add_row("auto_approve", str(cfg.auto_approve))

    console.print(table)


@app.command()
def doctor():
    """Check system dependencies and configuration."""
    _show_banner()

    console.print("[bold]🔍 System Check[/bold]\n")

    checks = []

    # Python version
    import platform
    py_ver = platform.python_version()
    py_ok = tuple(map(int, py_ver.split("."))) >= (3, 11)
    checks.append(("Python", py_ver, py_ok))

    # Config
    from evocder.config import DEFAULT_CONFIG_PATH
    config_exists = DEFAULT_CONFIG_PATH.exists()
    checks.append(("Config", str(DEFAULT_CONFIG_PATH), config_exists))

    # Rich
    try:
        import rich
        rich_ok = True
    except ImportError:
        rich_ok = False
    checks.append(("Rich", "installed" if rich_ok else "missing", rich_ok))

    # Optional: Streamlit
    try:
        import streamlit
        st_ok = True
    except ImportError:
        st_ok = False
    checks.append(("Streamlit", "installed" if st_ok else "not installed", st_ok))

    # Display
    table = Table(title="Dependency Check")
    table.add_column("Component", style="cyan")
    table.add_column("Status", style="white")
    table.add_column("OK?", style="bold")

    for name, status, ok in checks:
        table.add_row(name, status, "[green]✓[/green]" if ok else "[red]✗[/red]")

    console.print(table)

    all_ok = all(ok for _, _, ok in checks)
    if all_ok:
        console.print("\n[green]✅ All checks passed![/green]")
    else:
        console.print("\n[yellow]⚠ Some checks failed. Run [cyan]evocder onboard[/cyan] to fix.[/yellow]")


def _run_single_shot(query: str, cfg: AppConfig) -> None:
    """Run a single query and exit."""
    console.print(f"[dim]Query: {query}[/dim]")
    console.print()
    console.print("[yellow]🚧 Single-shot mode — full agent loop coming in Phase 2.[/yellow]")
    console.print("[dim]This scaffold demonstrates the CLI framework. The agent loop will be\n"
                   "implemented in the next development phase, integrating CD literature\n"
                   "search, hypothesis generation, and physical simulation.[/dim]")


def _run_interactive(cfg: AppConfig) -> None:
    """Run interactive chat mode."""
    console.print("[yellow]🚧 Interactive mode — full agent loop coming in Phase 2.[/yellow]")
    console.print()
    console.print("[dim]The interactive agent loop will be implemented in the next phase.\n"
                   "For now, use [cyan]evocder -q 'your question'[/cyan] for single-shot mode.[/dim]")
    console.print()
    console.print("[dim]Type [bold]Ctrl+C[/bold] to exit.[/dim]")

    try:
        while True:
            user_input = console.input("[bold cyan]evocder>[/bold cyan] ")
            if user_input.strip().lower() in ("exit", "quit", "/exit", "/quit"):
                break
            if user_input.strip():
                _run_single_shot(user_input, cfg)
    except (KeyboardInterrupt, EOFError):
        console.print()
        console.print("[dim]Goodbye! 👋[/dim]")


def _launch_webui(cfg: AppConfig) -> None:
    """Launch the Streamlit WebUI."""
    try:
        import streamlit.web.cli as stcli
        import sys
        from pathlib import Path

        app_path = Path(__file__).parent.parent.parent / "app" / "streamlit_app.py"
        if not app_path.exists():
            console.print("[red]❌ Streamlit app not found at {app_path}[/red]")
            return

        console.print(f"[green]🚀 Launching WebUI...[/green]")
        sys.argv = ["streamlit", "run", str(app_path)]
        stcli.main()
    except ImportError:
        console.print("[red]❌ Streamlit not installed. Run: pip install 'evo-cder[webui]'[/red]")
        console.print("[dim]Then try: evocder --ui webui[/dim]")


if __name__ == "__main__":
    app()
