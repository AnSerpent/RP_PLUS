import json
import os

DEFAULT_SETTINGS = {
    "first_run": True,
    "theme": "Dark",
    "accent_color": "#1f6aa5",
    "language": "ru",
    "startup": False,
    "minimize_to_tray": False,
    "notifications": True,
    "notification_sound": "default",
    "sound_volume": 70,
    "interface_scale": 100,
}

# Границы размера интерфейса (в процентах)
SCALE_MIN = 50
SCALE_MAX = 200
SCALE_STEP = 10


def clamp_scale(value):
    """Держит размер интерфейса в допустимых границах."""
    return max(SCALE_MIN, min(SCALE_MAX, int(value)))


class Settings:
    def __init__(self, file_path="settings.json"):
        self.file_path = file_path

    def load(self):
        if not os.path.exists(self.file_path):
            return DEFAULT_SETTINGS.copy()

        try:
            with open(self.file_path, encoding="utf-8") as file:
                data = json.load(file)
                for key, value in DEFAULT_SETTINGS.items():
                    if key not in data:
                        data[key] = value
                return data
        except json.JSONDecodeError:
            return DEFAULT_SETTINGS.copy()

    def save(self, data):
        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=2)

    def is_first_run(self):
        data = self.load()
        return data.get("first_run", True)

    def mark_first_run_done(self):
        data = self.load()
        data["first_run"] = False
        self.save(data)
