import subprocess
import sys
import types

from core.notifications import notifications_allowed, send_system_notification


def test_macos_uses_osascript_with_arguments():
    commands = []

    def runner(command, **options):
        commands.append(command)

    assert send_system_notification("RP+", "Готово", runner=runner, platform="darwin") is True
    assert commands[0] == [
        "osascript",
        "-e",
        "on run argv",
        "-e",
        "display notification (item 1 of argv) with title (item 2 of argv)",
        "-e",
        "end run",
        "Готово",
        "RP+",
    ]


def test_failed_command_returns_false():
    def runner(command, **options):
        raise subprocess.SubprocessError("нет доступа")

    assert send_system_notification("RP+", "Текст", runner=runner, platform="darwin") is False


def test_unsupported_platform_returns_false():
    calls = []

    def runner(command, **options):
        calls.append(command)

    assert send_system_notification("RP+", "Текст", runner=runner, platform="freebsd") is False
    assert calls == []


def test_windows_uses_winotify(monkeypatch):
    calls = []

    class FakeNotification:
        def __init__(self, **options):
            self.options = options

        def show(self):
            calls.append(self.options)

    fake_module = types.SimpleNamespace(Notification=FakeNotification)
    monkeypatch.setitem(sys.modules, "winotify", fake_module)

    assert send_system_notification("RP+", "Готово", platform="win32") is True
    assert calls == [{"app_id": "RP+", "title": "RP+", "msg": "Готово"}]


def test_windows_without_winotify_returns_false(monkeypatch):
    monkeypatch.setitem(sys.modules, "winotify", None)

    assert send_system_notification("RP+", "Готово", platform="win32") is False


def test_notifications_allowed_reads_setting():
    assert notifications_allowed({"notifications": True}) is True
    assert notifications_allowed({"notifications": False}) is False
    assert notifications_allowed({}) is True
    assert notifications_allowed(None) is True
