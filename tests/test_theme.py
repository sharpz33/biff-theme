"""python3 -m unittest discover tests"""
import json
import sys
import tomllib
import unittest
import xml.etree.ElementTree as ElementTree
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import build  # noqa: E402

VARIANTS = json.loads((ROOT / "palette.json").read_text())["variants"]
TEXT = ("fg", "soft", "muted", "accent", "red", "green", "yellow", "blue", "magenta", "cyan")
PARSERS = {".toml": tomllib.loads, ".json": json.loads, ".svg": ElementTree.fromstring,
           ".py": lambda text: compile(text, "theme", "exec")}


def contrast(a, b):
    def luminance(color):
        channels = (x / 255 for x in bytes.fromhex(color[1:]))
        r, g, b = (x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in channels)
        return 0.2126 * r + 0.7152 * g + 0.0722 * b
    high, low = sorted((luminance(a), luminance(b)), reverse=True)
    return (high + 0.05) / (low + 0.05)


class Theme(unittest.TestCase):
    def test_text_is_readable(self):
        """WCAG AA: every text colour reaches 4.5 on every surface it is used on."""
        pairs = [(text, surface) for text in TEXT for surface in ("bg", "panel", "select")]
        pairs += [(text, hue + "_bg") for text in ("fg", "soft") for hue in ("red", "green", "blue", "magenta")]
        pairs += [(hue, hue + "_bg") for hue in ("red", "green", "magenta")]
        pairs += [("fg", "highlight"), ("fg", "red_word"), ("fg", "green_word")]
        for mode, p in VARIANTS.items():
            for text, surface in pairs:
                with self.subTest(mode=mode, text=text, surface=surface):
                    self.assertGreaterEqual(contrast(p[text], p[surface]), 4.5)

    def test_dimmed_text_is_readable(self):
        """Herdr and others dim secondary text. Alacritty takes it from [colors.dim]."""
        for mode, p in VARIANTS.items():
            colors = tomllib.loads((ROOT / f"alacritty/biff-{mode}.toml").read_text())["colors"]
            dimmed = {**colors["dim"], "foreground": colors["primary"]["dim_foreground"]}
            del dimmed["black"]  # a background, see the template
            for name, color in dimmed.items():
                for surface in ("bg", "panel", "select"):
                    with self.subTest(mode=mode, dimmed=name, surface=surface):
                        self.assertGreaterEqual(contrast(color, p[surface]), 4.5)

    def test_herdr_never_uses_bright_black(self):
        """Alacritty draws dimmed bright black as black, the colour of the selected row."""
        custom = tomllib.loads((ROOT / "herdr/terminal.toml").read_text())["theme"]["custom"]
        self.assertNotIn("darkgray", custom.values())

    def test_files_match_templates(self):
        for path, text in build.outputs().items():
            with self.subTest(path=str(path)):
                self.assertEqual((ROOT / path).read_text(), text)

    def test_files_parse(self):
        for path, text in build.outputs().items():
            with self.subTest(path=str(path)):
                PARSERS.get(path.suffix, str)(text)
                self.assertNotIn("{{", text)


if __name__ == "__main__":
    unittest.main()
