"""Цвета интерфейса.

Две палитры — тёмная и светлая — плюс акцентный цвет, который меняется отдельно.
Значения читаются как атрибуты модуля: theme.BG, theme.TEXT, theme.ACCENT.

Важно: импортировать нужно сам модуль, а не отдельные имена.

    from core import theme      # правильно: theme.TEXT всегда актуальный
    from core.theme import TEXT # неправильно: значение застынет на моменте импорта
"""

DARK = {
    "bg": "#070D19",
    "panel": "#0B1220",
    "card": "#111C30",
    "surface": "#1D2A42",
    "text": "#F4F7FF",
    "text_secondary": "#9AAECC",
    "text_muted": "#7185A5",
    "border": "#1B2940",
    "success": "#43E6C0",
    "success_bg": "#10342F",
    "error": "#FF6666",
    "error_bg": "#3A1A1A",
    "error_border": "#7A2E2E",
}

LIGHT = {
    "bg": "#E8EDF5",
    "panel": "#F5F8FC",
    "card": "#FFFFFF",
    "surface": "#DCE4F0",
    "text": "#0B1220",
    "text_secondary": "#41506B",
    "text_muted": "#66799A",
    "border": "#D3DCEA",
    "success": "#0E9F7E",
    "success_bg": "#D7F5EC",
    "error": "#D92D20",
    "error_bg": "#FEE4E2",
    "error_border": "#F3B4AE",
}

# Цвета, которые предлагаются в настройках
ACCENT_PRESETS = ["#1f6aa5", "#8a2be2", "#00bcd4", "#9c27b0"]

DEFAULT_ACCENT = "#1f6aa5"

_current = {}
_accent = DEFAULT_ACCENT


def _shade(color, factor):
    """Затемнить (factor < 1) или осветлить (factor > 1) цвет вида #rrggbb."""
    color = color.lstrip("#")
    channels = [int(color[i : i + 2], 16) for i in (0, 2, 4)]
    shifted = [max(0, min(255, round(channel * factor))) for channel in channels]
    return "#" + "".join(f"{channel:02x}" for channel in shifted)


def _refresh_accent():
    _current["accent"] = _accent
    _current["accent_hover"] = _shade(_accent, 0.82)
    _current["accent_light"] = _shade(_accent, 1.30)


def configure(palette="dark", accent=None):
    """Переключить палитру: palette — "dark" или "light", accent — цвет вида #rrggbb."""
    global _current, _accent
    _current = dict(LIGHT if palette == "light" else DARK)
    if accent:
        _accent = accent
    _refresh_accent()


def __getattr__(name):
    """Позволяет читать theme.BG, theme.TEXT и остальные цвета как атрибуты."""
    key = name.lower()
    if key in _current:
        return _current[key]
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")


configure()
