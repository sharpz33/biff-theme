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
| [Antigravity CLI](#antigravity-cli) | none, follows the terminal |
| [Textual](#textual) | `textual/` |
| [Kitty](#kitty) | `kitty/` |
| [Neovim](#neovim) | `neovim/` |
| [Zed](#zed) | `zed/` |
| [Obsidian](#obsidian) | `obsidian/` |
| [Zen Browser](#zen-browser) | `zen/` |
| [btop](#btop) | `btop/` |
| [yazi](#yazi) | `yazi/` |
| [Omarchy](#omarchy) | `omarchy/` |
| [Wallpapers](#wallpapers) | `wallpapers/` |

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

Inline code stays in Claude Code's own blue: custom themes cannot change it yet ([issue 73837](https://github.com/anthropics/claude-code/issues/73837)).

Cursor gone in a multiplexer such as Herdr after a light/dark switch? Claude Code draws its cursor as an inverted cell, and Herdr fills that cell with the terminal colours it read when it attached. Let the terminal draw the cursor instead, in the theme's cursor colour: add `"env": { "CLAUDE_CODE_NATIVE_CURSOR": "1" }` to `~/.claude/settings.json`.

### Antigravity CLI

Antigravity CLI (1.5.25) has no custom themes, only built-in schemes. Its `terminal` scheme, the default, draws with the 16 terminal colours, so with Biff in your terminal it is Biff, light and dark. Pin it in `~/.gemini/antigravity-cli/settings.json`:

```json
{ "colorScheme": "terminal", "verbosity": "low", "showTips": false }
```

`verbosity` and `showTips` are not colours, but they calm the screen: tool calls fold into one line and the tips go away.

### Textual

Copy `textual/biff.py` next to your app. The docstring shows the five lines that register both variants and map Rich colour names such as `"bold yellow"` to Biff.

### Kitty

Copy `kitty/biff-light.conf` to `~/.config/kitty/light-theme.auto.conf` and `kitty/biff-dark.conf` to `~/.config/kitty/dark-theme.auto.conf`, then restart kitty. It follows the system appearance.

### Neovim

Copy `neovim/colors/biff.lua` to `~/.config/nvim/colors/` and run `:colorscheme biff`. It follows `'background'`.

### Zed

Copy `zed/biff.json` to `~/.config/zed/themes/` and pick Biff Light and Biff Dark in the theme selector.

### Obsidian

Copy `obsidian/biff.css` to `.obsidian/snippets/` in your vault and turn it on in Settings → Appearance → CSS snippets. It covers light and dark, and works with the default theme and with Minimal.

### Zen Browser

Copy `zen/userChrome.css` to the `chrome/` folder of your profile (`about:support` → Profile Folder), set `toolkit.legacyUserProfileCustomizations.stylesheets` to `true` in `about:config` and restart Zen.

### btop

Copy `btop/*.theme` to `~/.config/btop/themes/` and pick one in the options menu.

### yazi

Copy `yazi/biff-light.toml` to `~/.config/yazi/flavors/biff-light.yazi/flavor.toml`, do the same for dark, and add to `theme.toml`:

```toml
[flavor]
light = "biff-light"
dark = "biff-dark"
```

### Omarchy

Made for Omarchy 4.5, which builds the themes of its apps from one colour file:

```sh
git clone https://github.com/sharpz33/biff-theme ~/.local/share/biff-theme
mkdir -p ~/.config/omarchy/themes
ln -s ~/.local/share/biff-theme/omarchy/biff-{light,dark} ~/.config/omarchy/themes/
omarchy theme set biff-dark
```

### Wallpapers

| Home | Den | Work |
|---|---|---|
| ![Biff trots home with a ball](wallpapers/home-light.jpg) | ![Biff in a sunny study full of books](wallpapers/den-light.jpg) | ![Biff at a desk with a terminal](wallpapers/work-light.jpg) |
| ![Biff sleeps on a porch at night](wallpapers/home-dark.jpg) | ![Biff sleeps under a desk lamp](wallpapers/den-dark.jpg) | ![Biff on night duty](wallpapers/work-dark.jpg) |

`macos-*.heic` hold both variants and follow the macOS appearance. `iphone-15-pro-max-*.png` are 1290 × 2796: a plain scene and a street.

## Add an app

1. Add `templates/<app>/<file>`. Put `{mode}` in the file name to get one file per variant and use `{{bg}}`, or leave it out and use `{{light.bg}}` and `{{dark.bg}}`.
2. Run `python3 build.py` (Python 3.11 or newer, no dependencies).
3. Run `python3 -m unittest discover tests`.

Pull requests with new apps are welcome.

## Who is Biff

Biff was the dog of Heidi Stettner at Berkeley around 1980. He went to classes, rode the lifts of Evans Hall and fetched balls down its corridors. The Unix program [`biff`](https://man.openbsd.org/biff.1), which tells you that mail has arrived, is named after him. He lived to be 15. Legend says he barked at the mail carrier. According to Heidi, that is slander (Peter Salus, *A Quarter Century of UNIX*).

This theme started in a mail client named after the same dog.

## License

[MIT](LICENSE) for the colours and the code. The mascot and the wallpapers are not covered by it: use them on your own devices, but please not as your logo or for sale. They were drawn with an image model.
