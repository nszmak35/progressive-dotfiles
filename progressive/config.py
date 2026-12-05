# ---------------------------------------------------------------------------
# Progressive default configuration.
#
# Copy this file to ~/.config/progressive/config.py and edit it. Your file is
# executed on top of these defaults, so you may override single values:
#
#     Orbital.orbit_speed = 30
#     keys.append(["MODKEY", "b", "spawn", "firefox"])
#
# or replace whole tables with your own. The compositor reloads this file by
# itself whenever it is saved.
# ---------------------------------------------------------------------------

# Colors: "0xRRGGBBAA", "#RRGGBBAA", "#RRGGBB" or [r, g, b, a] floats (0..1).
# Durations are milliseconds. Animations are always enabled.


class Appearance:
    sloppyfocus = True                    # focus follows the mouse
    bypass_surface_visibility = False     # keep idle inhibitors working when hidden
    rootcolor = "0xECE6E5ff"              # the void behind everything
    fullscreen_bg = "0xECE6E5ff"
    rootimage = "~/000uton/wallpaper/snowroad.png"   # wallpaper ("" = none); a broken file is not applied
    rootimage_zoom = 1.5                 # wallpaper magnification at zoom_max relative to zoom_min (1.0 = never zooms)
    rootimage_pan = .15                   # share of the camera movement the wallpaper follows (0 = fixed)
    rootimage_animations = False
    rootimage_stars_visible = False
    scenefx_opacity_inactive = 1.0
    scenefx_opacity_active = 1.0
    scenefx_shadow = True
    scenefx_shadow_color = "0x4F252780"
    scenefx_shadow_color_focus = "0x4F2527b0"
    scenefx_shadow_blur_sigma = 20
    scenefx_shadow_blur_sigma_focus = 30
    scenefx_corner_radius = 0


# Number of tags (workspaces) of every monitor, 1..32. Every tag keeps its own windows,
# zoom, view and mode (space/orbital).
tags = 9


class Blur:
    blur = False
    blur_xray = True
    blur_radius = 5
    blur_num_passes = 3
    blur_noise = 0.02
    blur_brightness = 0.9
    blur_contrast = 0.9
    blur_saturation = 1.1


class Border_Details:
    # base border (borderpx), "start" ring (outer) and "end" ring (inner)
    borderpx = 0
    borderspx = 5
    borderepx = 5
    borderspx_offset = 0
    borderepx_negative_offset = 0
    border_color_type = "BrdStartEnd"     # BrdOriginal, BrdStart, BrdEnd, BrdStartEnd
    urgentcolor = "0x9A7424ff"
    bordercolor = "0xC8B4B4ff"
    focuscolor = "0x6B3537ff"
    borderscolor = "0xC8B4B4ff"
    borders_focuscolor = "0x6B3537ff"
    borders_urgentcolor = "0x9A7424ff"
    borderecolor = "0xECE6E5ff"
    bordere_focuscolor = "0xECE6E5ff"
    bordere_urgentcolor = "0xECE6E5ff"


class Animations:
    animation_type_open = "zoom"          # zoom, fade, none
    animation_type_close = "zoom"
    zoom_initial_ratio = 0.35
    fadein_begin_opacity = 1.0
    fadeout_begin_opacity = 1.0
    animation_duration_open = 450
    animation_duration_close = 320
    animation_duration_focus = 220
    animation_duration_camera = 750       # flying to a planet
    animation_duration_mode = 800         # 2D <-> 3D switch
    animation_duration_zoom = 520         # zoom in / out steps
    animation_duration_impact = 700       # collision shockwave and pulse
    animation_duration_orbit = 500        # orbit rings fading in and out
    animation_duration_color = 700        # rootcolor / star_color / starfield / rootimage after a reload
    animation_type_tag = "zoom"          # slide, fade, zoom, none
    animation_duration_tag = 525          # tag switch
    tag_slide_distance = 1.0              # slide: distance in monitor widths
    tag_slide_fadeout = 1.0               # slide: opacity the leaving windows end with (1.0 = no fade)
    tag_slide_fullview = False
    tag_animation_only_open = True
    animation_duration_fly = 140
    animation_curve_color = "0.4, 0.0, 0.2, 1.0"
    animation_curve_tag = "0.28, 0.67, 0.28, 1.04"
    animation_curve_open = "0.0,0.0,0.2,1.0"
    animation_curve_close = "0.0, 0.0, 0.2, 1.0"
    animation_curve_focus = "0.46, 1.0, 0.29, 0.99"
    animation_curve_camera = "0.46, 1.0, 0.29, 0.99"
    animation_curve_mode = "0.65, 0.0, 0.35, 1.0"
    animation_curve_impact = "0.22, 1.0, 0.36, 1.0"
    animation_curve_opafadein = "0.46, 1.0, 0.29, 0.99"
    animation_curve_opafadeout = "0.5, 0.5, 0.5, 0.5"

class Input:
    modkey = "super"                      # "super" or "alt": what MODKEY means
    keyboard_layout = "us,ru"                # e.g. "us,ru"
    keyboard_options = "grp:win_space_toggle"
    repeat_rate = 25
    repeat_delay = 600
    tap_to_click = True
    tap_and_drag = True
    drag_lock = True
    natural_scrolling = False
    disable_while_typing = True
    left_handed = False
    middle_button_emulation = False
    scroll_method = "LIBINPUT_CONFIG_SCROLL_2FG"
    click_method = "LIBINPUT_CONFIG_CLICK_METHOD_BUTTON_AREAS"
    send_events_mode = "LIBINPUT_CONFIG_SEND_EVENTS_ENABLED"
    accel_profile = "LIBINPUT_CONFIG_ACCEL_PROFILE_ADAPTIVE"
    accel_speed = 0.0
    button_map = "LIBINPUT_CONFIG_TAP_MAP_LRM"
    swipe_min_threshold = 20


class Orbital:
    # ---- planetary systems ------------------------------------------------
    orbit_gap = 200                  # free space between bodies on an orbit
    orbit_speed = 7.0              # satellite rotation, degrees/second (negative reverses)
    star_kepler = 1.0               # stars: outer orbits are slower by (R1/Rk)^kepler
    inclination = 0.0               # tilt of the orbit planes in degrees (visible in 3D)
    orbit_settle_rate = 5.0         # how fast radii and spacing ease after a change
    window_width = 900              # size requested for new windows
    window_height = 580

    # ---- orbit rings ------------------------------------------------------
    orbit_visible = True
    orbit_color = Border_Details.borderscolor
    orbit_opacity = 1.0
    orbit_thickness = 2.0           # pixels
    orbit_glow = True
    orbit_glow_width = 5.0
    orbit_glow_opacity = 0.12

    # ---- physics ----------------------------------------------------------
    mass_scale = 1.0                # mass = window area (megapixels) * mass_scale
    collision_scale = 1.12          # collision radius = 0.5 * sqrt(w*h) * collision_scale
    drag = 1.7                      # air resistance (1/s); higher stops sooner
    stop_speed = 40.0               # below this speed windows brake harder
    restitution = 0.82              # bounciness 0..1
    max_speed = 7000.0
    collision_min_speed = 25.0      # gentler contacts do not break systems
    scatter = 0.9                   # how violently satellites fly apart on impact
    scatter_min = 260.0
    fling_gain = 1.0                # multiplier for the throw speed when you let go
    fling_sample_ms = 90            # window used to measure the throw speed

    # ---- effects ----------------------------------------------------------
    impact_effects = True           # shockwave ring and pulse on collisions
    impact_color = "0x6B3537ff"
    pulse_strength = 0.045
    star_glow = True                # stars get a warm glow
    star_glow_color = "0x6B3537a0"
    star_glow_sigma = 60
    starfield = True                # parallax stars in the background (they fade in/out on reload)
    star_count = 140
    star_color = "0x6B3537ff"       # colour of the background stars (fades on reload too)
    star_parallax = 1.0

    # ---- camera -----------------------------------------------------------
    start_mode = "space"            # "space" (2D) or "orbital" (3D)
    zoom_min = 0.08
    zoom_max = 3.0
    zoom_step = 1.15
    camera_distance = 1400.0        # eye distance, controls perspective strength
    orbital_pitch = 38.0            # 3D view angle in degrees (90 = top-down)
    orbital_yaw = 22.0
    fly_step = 160.0                # distance of one fly_* key press
    rotate_step = 6.0               # degrees of one camera_rotate_* key press
    follow_new_windows = False       # new windows become satellites of the focused system
    focus_fit = True                # zoom so that the whole focused system fits
    focus_fit_ratio = 1.0


# Commands started with the compositor.
autostart = [
    "pipewire",
    "pipewire-pulse",
    "wireplumber",
    "wl-copy",
    "mako",
    "dbus-update-activation-environment --all",
    "pkill -q xdg-desktop-portal",
    "pkill -q xdg-desktop-portal-wlr",
    "/usr/libexec/xdg-desktop-portal-wlr",
    "/usr/libexec/xdg-desktop-portal",
    "waybar",
]

# Window rules. appid/title are glob patterns.
#   role: "auto" | "planet" | "star" | "satellite" | "float"
#   tag:  1..tags, the window opens on this tag (default: the current one)
rules = [
    # {"appid": "firefox", "tag": 2},
    # {"appid": "pavucontrol", "role": "float"},
    # {"appid": "pavucontrol", "role": "planet", "width": 1280, "height": 720}
    #{"appid": "[Cc]hromium*", "tag": 8}
]

# Outputs: [name substring or None, scale, transform, x, y]  (x/y -1: automatic)
monrules = [
    [None, 1.0, "WL_OUTPUT_TRANSFORM_NORMAL", -1, -1],
]

# Keyboard: [modifiers, keysym, action, argument]
# Modifiers are joined with "|": MODKEY SUPER ALT CTRL SHIFT.
# Actions: spawn killclient quit
#   togglemode detach togglestar focusnext focusprev focusparent focuschild
#   cameracenter cameraoverview camerareset zoomin zoomout flyforward flyback flyleft flyright
#   flyup flydown rotateleft rotateright rotateup rotatedown toggleorbits
#   orbitspeed(+/-degrees) togglefullscreen focusmon sendmon chvt
#   view(tag) tag(tag: move the focused window) cycletag(+1/-1)
keys = [
    ["MODKEY|SHIFT", "s", "togglemode", None],      # 2D <-> 3D
    ["MODKEY", "a", "detach", None],                # satellite -> independent planet
    ["MODKEY", "o", "togglestar", None],            # planet <-> star (individual orbits)
    ["MODKEY", "y", "spawn", "pkill -SIGUSR2 waybar"],
    ["MODKEY", "t", "spawn", "wate"],
    ["MODKEY|SHIFT", "t", "spawn", "wate -l -s kwsh 'nvim ~/.config/progressive/config.py'"],
    ["MODKEY", "r", "spawn", "rofi -show window -window-thumbnail -show-icons -theme ~/.config/rofi/we.rasi.d"],
    ["MODKEY", "e", "spawn", "xeyes"],
    ["MODKEY", "q", "killclient", None],
    ["MODKEY|SHIFT", "j", "planetstack", "1"],      # next window of the system becomes the planet
    ["MODKEY|SHIFT", "k", "planetstack", "-1"],
    ["MODKEY", "y", "spawn", "pkill -SIGUSR2 waybar"],
    ["MODKEY|CTRL", "q", "quit", None],
    ["MODKEY", "f", "togglefullscreen", None],
    ["MODKEY|SHIFT", "p", "toggleplanetary", None],

    ["MODKEY", "b", "spawn", "qutebrowser"],
    ["MODKEY", "Tab", "focusnext", None],
    ["MODKEY|SHIFT", "Tab", "focusprev", None],
    ["MODKEY", "Up", "focusparent", None],
    ["MODKEY", "Down", "focuschild", None],
    ["MODNONE", "Print", "spawn", "python /home/nszmak/solux/screen.py"],
    ["MODKEY", "End", "spawn", "loginctl suspend"],
    ["MODKEY", "c", "cameracenter", None],
    ["MODKEY", "grave", "cameraoverview", None],    # zoom out to see every system, again to return
    ["MODKEY", "0", "camerareset", None],
    ["MODKEY", "equal", "zoomin", None],
    ["MODKEY", "minus", "zoomout", None],
    ["MODKEY", "p", "toggleorbits", None],
    ["MODKEY", "x", "orbitspeed", "2"],
    ["MODKEY|SHIFT", "x", "orbitspeed", "-2"],
    ["MODKEY|SHIFT", "b", "spawn", "chromium"],

    ["MODKEY", "w", "flyforward", None],
    ["MODKEY", "s", "flyback", None],
    ["MODKEY", "j", "flyleft", None],
    ["MODKEY", "l", "flyright", None],
    ["MODKEY|CTRL", "w", "flyup", None],
    ["MODKEY|CTRL", "s", "flydown", None],
    ["MODKEY|ALT", "Left", "rotateleft", None],
    ["MODKEY|ALT", "Right", "rotateright", None],
    ["MODKEY|ALT", "Up", "rotateup", None],
    ["MODKEY|ALT", "Down", "rotatedown", None],

    ["MODKEY", "comma", "focusmon", "-1"],
    ["MODKEY", "period", "focusmon", "1"],
    ["MODKEY|SHIFT", "comma", "sendmon", "-1"],
    ["MODKEY|SHIFT", "period", "sendmon", "1"],

    ["MODKEY", "Right", "cycletag", "1"],           # next / previous tag
    ["MODKEY", "Left", "cycletag", "-1"],
]

# Virtual terminals: CTRL+ALT+F1..F12.
for vt in range(1, 13):
    keys.append(["CTRL|ALT", "F%d" % vt, "chvt", str(vt)])

# Tags: MODKEY+1..9 shows a tag, MODKEY+SHIFT+1..9 sends the focused window there.
for n in range(1, 10):
    keys.append(["MODKEY", str(n), "view", str(n)])
    keys.append(["MODKEY|SHIFT", str(n), "tag", str(n)])

# Mouse: [click target, modifiers, button, action, argument]
#   targets: ClkClient (over a window), ClkRoot (empty space)
#   actions: moveresize(move|resize) camerapan focusfly zoomin zoomout
buttons = [
    ["ClkClient", "NONE", "BTN_LEFT", "focusfly", None],      # click a window of another system: fly there
    ["ClkClient", "MODKEY|ALT", "BTN_LEFT", "moveresize", "move2"],
    ["ClkClient", "MODKEY", "BTN_LEFT", "moveresize", "move"],
    ["ClkClient", "MODKEY", "BTN_RIGHT", "moveresize", "resize"],
    ["ClkClient", "MODKEY", "BTN_MIDDLE", "camerapan", None],
    ["ClkRoot", "NONE", "BTN_LEFT", "camerapan", None],
    ["ClkRoot", "NONE", "BTN_MIDDLE", "camerapan", None],
    ["ClkRoot", "MODKEY", "BTN_LEFT", "camerapan", None],
    ["ClkClient", "MODKEY", "SCROLL_UP", "zoomin", None],
    ["ClkClient", "MODKEY", "SCROLL_DOWN", "zoomout", None],
    ["ClkRoot", "MODKEY", "SCROLL_UP", "zoomin", None],
    ["ClkRoot", "MODKEY", "SCROLL_DOWN", "zoomout", None],
    ["ClkRoot", "NONE", "SCROLL_UP", "zoomin", None],
    ["ClkRoot", "NONE", "SCROLL_DOWN", "zoomout", None],
    ["ClkRoot", "MODKEY|CTRL", "BTN_LEFT", "camerareset", None],
    ["ClkRoot", "MODKEY|SHIFT", "SCROLL_UP", "focusnext", None],
    ["ClkRoot", "MODKEY|SHIFT", "SCROLL_DOWN", "focusprev", None],
    ["ClkClient", "MODKEY|SHIFT", "SCROLL_UP", "focusnext", None],
    ["ClkClient", "MODKEY|SHIFT", "SCROLL_DOWN", "focusprev", None]
]

# Touchpad gestures. Every row is [kind, ..., action, argument]; they are reloaded with the file.
#   SWIPE   ["SWIPE", "left|right|up|down", fingers, action, arg]     one action when the swipe is over
#   TRAVEL  ["TRAVEL", "MODS", fingers, action, arg]                 while MODS are held the fingers drag like a
#           mouse with a held button (canvasdrag, moveresize "move"/"resize"/"move2"); any other action runs once
#   TZOOM   ["TZOOM", "ZoomRoot|ZoomClient", "in|out", fingers, action, arg]    pinch, empty space / over a window
#   TROTATE ["TROTATE", "RotateRoot|RotateClient", "left|right", fingers, action, arg]   twist (rotateleft/right)
gestures = [
    ["SWIPE", "left", 3, "cycletag", -1],
    ["SWIPE", "right", 3, "cycletag", 1],
    ["SWIPE", "right", 3, "focusprev", None],
    ["SWIPE", "left", 4, "focusnext", None],
    ["SWIPE", "right", 4, "focusprev", None],
    ["SWIPE", "up", 4, "togglemode", None],
    ["SWIPE", "down", 4, "camerareset", None],
    ["TRAVEL", "MODKEY", 3, "canvasdrag", 0],
    ["TRAVEL", "MODKEY", 4, "moveresize", "move"],
    ["TRAVEL", "MODKEY|SHIFT", 4, "moveresize", "move2"],
    ["TRAVEL", "ALT", 3, "moveresize", "resize"],
    ["TZOOM", "ZoomRoot", "out", 2, "zoomin", None],
    ["TZOOM", "ZoomRoot", "in", 2, "zoomout", None],
    ["TZOOM", "ZoomClient", "out", 2, "zoomin", None],
    ["TZOOM", "ZoomClient", "in", 2, "zoomout", None],
]
