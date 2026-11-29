"""Проверки переводов между форматом settings.json и подписями интерфейса."""

from core.settings import SCALE_MAX, SCALE_MIN, clamp_scale
from pages.settings_page import (
    LABEL_TO_LANGUAGE,
    LABEL_TO_SOUND,
    LABEL_TO_THEME,
    LANGUAGE_TO_LABEL,
    SOUND_TO_LABEL,
    THEME_TO_LABEL,
)


def test_theme_labels_round_trip():
    for code, label in THEME_TO_LABEL.items():
        assert LABEL_TO_THEME[label] == code


def test_language_labels_round_trip():
    for code, label in LANGUAGE_TO_LABEL.items():
        assert LABEL_TO_LANGUAGE[label] == code


def test_sound_labels_round_trip():
    for code, label in SOUND_TO_LABEL.items():
        assert LABEL_TO_SOUND[label] == code


def test_clamp_scale_keeps_value_in_bounds():
    assert clamp_scale(0) == SCALE_MIN
    assert clamp_scale(100) == 100
    assert clamp_scale(9999) == SCALE_MAX
