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
        "bg": "{{light.bg}}", "panel": "{{light.panel}}", "select": "{{light.select}}", "line": "{{light.line}}",
        "muted": "{{light.muted}}", "fg": "{{light.fg}}", "accent": "{{light.accent}}", "gold": "{{light.gold}}",
        "red": "{{light.red}}", "green": "{{light.green}}", "yellow": "{{light.yellow}}",
        "blue": "{{light.blue}}", "magenta": "{{light.magenta}}", "cyan": "{{light.cyan}}",
    },
    "dark": {
        "bg": "{{dark.bg}}", "panel": "{{dark.panel}}", "select": "{{dark.select}}", "line": "{{dark.line}}",
        "muted": "{{dark.muted}}", "fg": "{{dark.fg}}", "accent": "{{dark.accent}}", "gold": "{{dark.gold}}",
        "red": "{{dark.red}}", "green": "{{dark.green}}", "yellow": "{{dark.yellow}}",
        "blue": "{{dark.blue}}", "magenta": "{{dark.magenta}}", "cyan": "{{dark.cyan}}",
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
