# progressive-dotfiles

Personal dotfiles for a light, rose-on-snow Wayland desktop built around my own compositor, **progressive**. Every program shares one palette ("Snow Road", taken from the wallpaper) and one font, so the whole desktop looks like a single piece.

![Desktop preview](preview/screenshot.png)

## Contents

| Folder | Program | What it configures |
| --- | --- | --- |
| `progressive/` | [progressive](#progressive) (Wayland compositor) | Appearance, animations, orbital layout and physics, input, key bindings, mouse, touchpad gestures, autostart |
| `waybar/` | [Waybar](https://github.com/Alexays/Waybar) | Bottom bar: logo, workspaces, mode, focused window, clock, keyboard layout, battery, network, power, tray |
| `rofi/` | [rofi](https://github.com/davatorium/rofi) | Application launcher and window switcher (two-column list with icons) |
| `wate/` | wate (terminal) | Font, padding, colors, ANSI palette, key and mouse bindings |
| `kwsh/` | kwsh (shell) | Prompt, syntax highlighting colors, aliases, key bindings |
| `nvim/` | [Neovim](https://neovim.io) | `init.vim`: options, plugins (vim-plug), key bindings, Snow Road highlight groups, lualine theme |
| `qutebrowser/` | [qutebrowser](https://qutebrowser.org) | Colors for every UI part, search engine, start page, a few bindings |
| `btop/` | [btop](https://github.com/aristocratos/btop) | `btop.conf` and the `fog-stone` theme |
| `fastfetch/` | [fastfetch](https://github.com/fastfetch-cli/fastfetch) | Module list and colors, Void logo |
| `mygtktheme/` | GTK 3 / GTK 4 theme `greymon` | Light, square-cornered theme in the same palette |
| `wallpaper/` | - | `snowroad.png`, the wallpaper the palette comes from |
| `preview/` | - | Screenshot used in this README |

## progressive

A Wayland compositor on wlroots 0.20 and scenefx 0.5 with a single *orbital* layout: windows are laid out as planets, stars and satellites on a zoomable canvas that can switch between a 2D (`space`) and a 3D (`orbital`) view. It has its own IPC and a control tool, `progressivectl`, which Waybar uses to show the current window, mode and keyboard layout.

The config is a Python file that is executed on top of the defaults and reloaded on save, so single values can be overridden. `progressive/config.py` is the only file here that keeps its comments, because it documents every option.

Some default bindings (`MODKEY` is Super):

| Keys | Action |
| --- | --- |
| `MODKEY + T` | Terminal (wate) |
| `MODKEY + R` | Window switcher (rofi) |
| `MODKEY + B` / `MODKEY + SHIFT + B` | qutebrowser / chromium |
| `MODKEY + Q` | Close window |
| `MODKEY + 1..9` | Switch to tag, `+ SHIFT` moves the window |
| `MODKEY + SHIFT + S` | Toggle 2D / 3D mode |
| `MODKEY + W/S/J/L` | Fly the camera forward / back / left / right |
| `MODKEY + grave` | Zoom out to see every system |
| `MODKEY + Space` | Switch keyboard layout (`us,ru`) |

## Palette: Snow Road

| Role | Color |
| --- | --- |
| background | `#ECE6E5` |
| surface | `#E4DBDB` |
| surface 2 | `#DDD1D0` |
| border | `#C8B4B4` |
| text / accent | `#6B3537` |
| accent 2 | `#875C5D` |
| subtext | `#946E6F` |
| red | `#A8403F` |
| green | `#5F7A4F` |
| yellow | `#9A7424` |

## Font

Everything uses **Libertinus Mono**, part of the [Libertinus](https://github.com/alerque/libertinus) font family by Khaled Hosny and contributors (maintained by Caleb Maclennan), licensed under the SIL Open Font License 1.1. Releases: https://github.com/alerque/libertinus/releases

Nerd Font symbols are used for the Waybar and rofi icons, so a Nerd Font fallback is needed for them to render. rofi expects the `Papirus-dark` icon theme.

## Installation

Back up your own configs first, then copy the folders you want:

```sh
git clone <this repo> ~/progressive-dotfiles
cd ~/progressive-dotfiles

mkdir -p ~/.config
cp -r progressive waybar rofi wate kwsh qutebrowser btop fastfetch ~/.config/

mkdir -p ~/.config/nvim
cp nvim/init.vim ~/.config/nvim/init.vim     # then run :PlugInstall

mkdir -p ~/.themes
cp -r mygtktheme ~/.themes/greymon           # or /usr/share/themes/greymon; select it with nwg-look
```

Things to adjust for your machine:

- `progressive/config.py`: `rootimage` points to the wallpaper (`wallpaper/snowroad.png` in this repo), and the `Print` binding runs a screenshot script at `/home/nszmak/solux/screen.py`, which is not included.
- `waybar/config.jsonc`: the power button runs `~/.config/mango/waybar/scripts/power-menu.sh`, which is not included.
- `rofi/we.rasi.d` is loaded with `rofi -theme ~/.config/rofi/we.rasi.d`; it imports `theme.rasi` from the same folder.
- `kwsh` aliases assume Void Linux (`doas`, `xbps-install`).

## Credits

- The rofi layout is a fork of the rofi config from [Zproger/bspwm-dotfiles](https://github.com/Zproger/bspwm-dotfiles/tree/main/config/rofi). The upstream folder has `catppuccin.rasi` (colors) and `config.rasi` (layout); here the colors were replaced with the Snow Road palette in `theme.rasi`, and the layout was adapted in `we.rasi.d`.
- Font: Libertinus Mono, see above.
