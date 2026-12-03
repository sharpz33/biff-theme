<p align="center">
  <img src="assets/biff.png" width="180" alt="Biff, a pixel art golden retriever">
</p>

<h1 align="center">Biff Theme</h1>

<p align="center">A warm light and dark theme for terminals and the tools that live in them.<br>
Its colours come from a golden retriever.</p>

![Biff Light in a terminal](assets/preview-light.png)
![Biff Dark in a terminal](assets/preview-dark.png)

## Why another theme

- **Light and dark are equals.** Same roles, same warmth. Switch at sunset and nothing moves.
- **Readable by test.** Every text colour reaches a contrast of at least 4.5:1 (WCAG AA) on every surface it is used on, and the tests fail if a change breaks that. Gold is too pale for text on a light background, so there it becomes brown.
- **One palette file.** `palette.json` holds the colours, `templates/` holds one template per app, and `build.py` writes the rest.

## Palette

![Biff palette](assets/palette.svg)

## Install

| App | Files |
|---|---|
| [Alacritty](#alacritty) | `alacritty/` |
| [Herdr](#herdr) | `herdr/` |
| [Pi](#pi) | `pi/` |
| [Claude Code](#claude-code) | `claude-code/` |
| [Textual](#textual) | `textual/` |

Programs that use the 16 terminal colours (git, bat with `--theme=ansi`, most TUIs) need nothing: they follow the terminal.

### Alacritty

Copy `alacritty/biff-light.toml` and `alacritty/biff-dark.toml` to `~/.config/alacritty/`, then import one in `alacritty.toml`:

```toml
[general]
import = ["~/.config/alacritty/biff-light.toml"]
```

`black` is always a quiet background and `white` is always readable text, in both variants.

### Herdr

Paste one of these into `~/.config/herdr/config.toml` and run `herdr server reload-config`:

- `herdr/terminal.toml` takes the colours from the terminal. Use it with a Biff terminal theme. Herdr then follows every light/dark switch at once. This is the one for Alacritty.
- `herdr/biff.toml` has its own true colours and switches when the terminal reports a light/dark change.

### Pi

Copy `pi/*.json` to `~/.pi/agent/themes/` and set the theme in `~/.pi/agent/settings.json`:

```json
{ "theme": "biff-light" }
```

### Claude Code

Copy `claude-code/*.json` to `~/.claude/themes/`, restart Claude Code once if the folder is new, then pick Biff in `/theme`.

### Textual

Copy `textual/biff.py` next to your app. The docstring shows the five lines that register both variants and map Rich colour names such as `"bold yellow"` to Biff.

## Add an app

1. Add `templates/<app>/<file>`. Put `{mode}` in the file name to get one file per variant and use `{{bg}}`, or leave it out and use `{{light.bg}}` and `{{dark.bg}}`.
2. Run `python3 build.py` (Python 3.11 or newer, no dependencies).
3. Run `python3 -m unittest discover tests`.

Pull requests with new apps are welcome.

## Who is Biff

Biff was the dog of Heidi Stettner at Berkeley around 1980. He went to classes, rode the lifts of Evans Hall and fetched balls down its corridors. The Unix program [`biff`](https://man.openbsd.org/biff.1), which tells you that mail has arrived, is named after him. He lived to be 15. Legend says he barked at the mail carrier. According to Heidi, that is slander (Peter Salus, *A Quarter Century of UNIX*).

This theme started in a mail client named after the same dog.

## License

[MIT](LICENSE) for the colours and the code. The mascot picture is not covered by it: please do not use it as your own logo.
