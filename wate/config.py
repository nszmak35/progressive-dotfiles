font = "Libertinus Mono:size=11"
pad = "12x12"
size = "80x24"
scrollback = 1000
shell = ""
term = "xterm-256color"
title = "wate"
app_id = "wate"
alpha: float = 1.0
process_saver = False

class Mouse:
    hide_when_typing: bool = True

class Cursor:
    style: str = "block"
    color: str = ""

class Colors:
    fg: str = "0x6B3537ff"
    bg: str = "0xECE6E5ff"

class Ansi_Colors:
    regular0: str = "0x3B2426ff"
    regular1: str = "0xA8403Fff"
    regular2: str = "0x5F7A4Fff"
    regular3: str = "0x9A7424ff"
    regular4: str = "0x4F6A8Aff"
    regular5: str = "0x8A4A74ff"
    regular6: str = "0x4A7A78ff"
    regular7: str = "0xA58585ff"
    bright0: str = "0x7A6264ff"
    bright1: str = "0xC25A58ff"
    bright2: str = "0x7C9A6Aff"
    bright3: str = "0xB8923Aff"
    bright4: str = "0x6C8BAEff"
    bright5: str = "0xAA6A92ff"
    bright6: str = "0x62989Aff"
    bright7: str = "0xBFA8A8ff"

class Selection_Links_colors:
    selection_fg: str = "0x6B3537ff"
    selection_bg: str = "0xD0BFBFff"
    urls: str = "0x875C5Dff"

keys = [
    ["CTRL", "equal", "fontsize", 1],
    ["CTRL", "minus", "fontsize", -1],
]

buttons = [
    ["CTRL", "wheel_up", "fontsize", 1],
    ["CTRL", "wheel_down", "fontsize", -1],
]
