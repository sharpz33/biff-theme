#!/usr/bin/env python3
"""Render templates/ with palette.json into one folder per app.

A template named `x-{mode}.ext` renders twice, once per variant, and uses {{bg}}.
Any other template renders once and uses {{light.bg}} and {{dark.bg}}.

build.py          write the files
build.py --check  exit 1 when a committed file differs from its template
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def render(text, colors):
    def value(match):
        key = match.group(1)
        if key.endswith(".rgb") and key[:-4] in colors:  # "1, 2, 3" for CSS
            return ", ".join(str(part) for part in bytes.fromhex(colors[key[:-4]][1:]))
        if key not in colors:
            raise SystemExit(f"unknown palette key: {key}")
        return colors[key]
    return re.sub(r"\{\{([\w.]+)\}\}", value, text)


def outputs():
    """Map every generated path to its content."""
    variants = json.loads((ROOT / "palette.json").read_text())["variants"]
    both = {f"{mode}.{key}": color for mode, colors in variants.items() for key, color in colors.items()}
    files = {}
    for template in sorted((ROOT / "templates").rglob("*.*")):
        path = template.relative_to(ROOT / "templates")
        text = template.read_text()
        if "{mode}" in path.name:
            for mode, colors in variants.items():
                name = path.name.replace("{mode}", mode)
                files[path.with_name(name)] = render(text, {**colors, "mode": mode, "Mode": mode.capitalize()})
        else:
            files[path] = render(text, both)
    return files


def main():
    check = sys.argv[1:] == ["--check"]
    stale = []
    for path, text in outputs().items():
        target = ROOT / path
        if target.exists() and target.read_text() == text:
            continue
        stale.append(str(path))
        if not check:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text)
    if check and stale:
        raise SystemExit("run build.py, out of date: " + ", ".join(stale))


if __name__ == "__main__":
    main()
