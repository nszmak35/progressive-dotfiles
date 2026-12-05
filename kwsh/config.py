autostart = [
    ""
]

class PS1_settings:
    ps1_mini_shell = {
        "_pwd": {
            "spawn": "pwd",
            "!homedir": "~",
            "color": "0xAC8E8Eff"
        },
        "_dollar": {
            "spawn": "echo $",
            "color": "0x6B3537ff"
        },
    }

    PS1 = "[_pwd] [_dollar] "
    PS2 = "> "

class Syntax_lightning_settings:
    syn_correct: str = "0x5F7A4Fff"
    syn_mistake: str = "0xA8403Fff"
    syn_element_string: str = "0x875C5Dff"
    syn_element_int: str = "0x946E6Fff"
    syn_operators: str = "0x6B3537ff"
    syn_tablet: str = "0xAC8E8Eff"

aliases: dict[str, str] = {
    "ll": "ls -l",
    "mci": "doas make clean install",
    "brct": "doas brightnessctl set 100%",
    "xi": "doas xbps-install"
}

keys: list[list] = [
    ["CTRL|", "l", "spawn", "clear"],
    ["ALT", "x", "spawn", "fastfetch"],
    ["NONE", "Up", "history", 1],
    ["NONE", "Down", "history", -1],
    ["CTRL", "r", "reload_config", "NONE"],
]
