"""Системные уведомления.

Слой без Tkinter: его можно вызывать из любого места, в том числе из фонового потока.
Если система не умеет показывать уведомления или запретила их — возвращаем False,
а решение, что делать дальше, принимает вызывающий код.
"""

import shutil
import subprocess
import sys

APP_NAME = "RP+"

MACOS_SCRIPT = [
    "osascript",
    "-e",
    "on run argv",
    "-e",
    "display notification (item 1 of argv) with title (item 2 of argv)",
    "-e",
    "end run",
]


def notifications_allowed(settings_data):
    """Смотрит настройку «Уведомления» в словаре из settings.json."""
    if not settings_data:
        return True
    return bool(settings_data.get("notifications", True))


def send_system_notification(title, body, runner=None, platform=None):
    """Показать системное уведомление.

    runner и platform подставляются в тестах, чтобы не трогать настоящую систему.
    Возвращает True, если уведомление удалось показать.
    """
    runner = runner if runner is not None else subprocess.run
    platform = platform if platform is not None else sys.platform

    options = {"check": True, "capture_output": True, "timeout": 5}

    try:
        if platform == "darwin":
            # Текст передаётся аргументами, а не вклеивается в скрипт:
            # так кавычки и переносы строк не ломают команду.
            runner([*MACOS_SCRIPT, body, title], **options)
            return True

        if platform.startswith("linux") and shutil.which("notify-send"):
            runner(["notify-send", title, body], **options)
            return True

        if platform.startswith("win"):
            return _send_windows(title, body)

        return False

    except OSError, subprocess.SubprocessError:
        return False


def _send_windows(title, body):
    """Windows 10/11: тост через winotify. Пакет ставится только на Windows."""
    try:
        from winotify import Notification  # type: ignore[import-not-found]
    except ImportError:
        return False

    try:
        Notification(app_id=APP_NAME, title=title, msg=body).show()
    except Exception:  # noqa: BLE001 - winotify может упасть по-разному
        return False

    return True
