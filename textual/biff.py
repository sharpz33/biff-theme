"""Biff for Textual apps: https://github.com/sharpz33/biff-theme
Generated from palette.json, edit templates/ instead.

    from biff import ANSI, THEMES

    class MyApp(App):
        def __init__(self):
            super().__init__()
            self.ansi_theme_light, self.ansi_theme_dark = ANSI["light"], ANSI["dark"]
            for theme in THEMES.values():
                self.register_theme(theme)
            self.theme = "biff-light"

ANSI maps Rich colour names ("yellow", "bold red") to Biff, so existing styles need no edits.
"""
from rich.terminal_theme import TerminalTheme
from textual.theme import Theme

PALETTE = {
    "light": {
        "bg": "#fffdf9", "panel": "#f8f1e4", "select": "#fbefd2", "line": "#e2d3b8",
        "muted": "#7a6a62", "fg": "#2a1a1e", "accent": "#9a5a1f", "gold": "#f2b84b",
        "red": "#b3362b", "green": "#5b7212", "yellow": "#8f5c0a",
        "blue": "#35588f", "magenta": "#8c3d68", "cyan": "#23696b",
    },
    "dark": {
        "bg": "#1b1716", "panel": "#2a2421", "select": "#33291c", "line": "#4a3d30",
        "muted": "#a49688", "fg": "#efe6da", "accent": "#f2b84b", "gold": "#f2b84b",
        "red": "#ec8570", "green": "#c8dc4a", "yellow": "#f2b84b",
        "blue": "#93b4e0", "magenta": "#dc9aba", "cyan": "#86c5bb",
    },
}


def _theme(mode: str) -> Theme:
    p = PALETTE[mode]
    return Theme(
        name=f"biff-{mode}", dark=mode == "dark", primary=p["accent"], secondary=p["muted"], accent=p["accent"],
        foreground=p["fg"], background=p["bg"], surface=p["bg"], panel=p["panel"],
        warning=p["yellow"], error=p["red"], success=p["green"],
        variables={
            "border": p["accent"], "border-blurred": p["line"], "footer-key-foreground": p["accent"],
            "block-cursor-background": p["select"], "block-cursor-foreground": p["fg"],
            "block-cursor-text-style": "none",
            "block-cursor-blurred-background": p["select"], "block-cursor-blurred-foreground": p["fg"],
            "input-selection-background": p["gold"] + " 45%",
            "scrollbar": p["line"], "scrollbar-hover": p["muted"], "scrollbar-active": p["accent"],
            "scrollbar-background": p["bg"], "scrollbar-background-hover": p["bg"],
            "scrollbar-background-active": p["bg"], "scrollbar-corner-color": p["bg"],
        })


def _ansi(mode: str) -> TerminalTheme:
    p = {key: tuple(bytes.fromhex(color[1:])) for key, color in PALETTE[mode].items()}
    return TerminalTheme(p["bg"], p["fg"], [p[key] for key in (
        "fg", "red", "green", "yellow", "blue", "magenta", "cyan", "muted")])


THEMES = {mode: _theme(mode) for mode in PALETTE}
ANSI = {mode: _ansi(mode) for mode in PALETTE}
