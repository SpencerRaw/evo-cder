"""
ASCII art banner for evo-CDer CLI startup.

Rendered with Rich for terminal styling.
"""

from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.style import Style

BANNER_ASCII = r"""
 ███████╗██╗   ██╗ ██████╗       ██████╗██████╗ ███████╗██████╗
 ██╔════╝██║   ██║██╔═══██╗     ██╔════╝██╔══██╗██╔════╝██╔══██╗
 █████╗  ██║   ██║██║   ██║     ██║     ██║  ██║█████╗  ██████╔╝
 ██╔══╝  ╚██╗ ██╔╝██║   ██║     ██║     ██║  ██║██╔══╝  ██╔══██╗
 ███████╗ ╚████╔╝ ╚██████╔╝     ╚██████╗██████╔╝███████╗██║  ██║
 ╚══════╝  ╚═══╝   ╚═════╝       ╚═════╝╚═════╝ ╚══════╝╚═╝  ╚═╝
"""

TAGLINE = "Self-Evolving AI Scientist for Carbon Dots Research"


def render_banner(console: Console | None = None) -> None:
    """Render the ASCII art banner with Rich styling."""
    if console is None:
        console = Console()

    # Gradient colors: cool blue → teal → green (carbon dots theme)
    gradient_colors = [
        "#4FC3F7", "#42A5F5", "#1E88E5", "#1565C0",
        "#0097A7", "#00838F", "#00695C",
    ]

    # Build the banner text with gradient
    lines = BANNER_ASCII.strip("\n").split("\n")
    styled_lines = []
    for i, line in enumerate(lines):
        color_idx = int(i * (len(gradient_colors) - 1) / max(len(lines) - 1, 1))
        color = gradient_colors[color_idx]
        styled_lines.append(Text(line, style=Style(color=color, bold=True)))

    banner = Text("\n").join(styled_lines)

    # Add tagline below
    tagline = Text(f"\n  {TAGLINE}", style=Style(color="#B0BEC5", italic=True))
    version = Text(f"  v{__import__('evocder').__version__}", style=Style(color="#546E7A"))

    full_banner = Text.assemble(banner, tagline, version)

    panel = Panel(
        full_banner,
        border_style=Style(color="#1565C0"),
        padding=(1, 2),
        title="🔬",
        title_align="left",
    )
    console.print(panel)


if __name__ == "__main__":
    render_banner()
