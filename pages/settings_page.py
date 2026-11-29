import json
import webbrowser
from tkinter import filedialog, messagebox

import customtkinter as ctk

from components.settings_about_card import SettingsAboutCard
from components.settings_appearance_card import SettingsAppearanceCard
from components.settings_data_card import SettingsDataCard
from components.settings_main_card import SettingsMainCard
from components.settings_timers import SettingsTimers
from core import theme
from core.settings import SCALE_STEP, Settings, clamp_scale
from core.storage import Storage, is_valid_history

GITHUB_URL = "https://github.com/AnSerpent/RP_PLUS"

# ─── Перевод между форматом файла и подписями в интерфейсе ───

# файл → интерфейс
THEME_TO_LABEL = {
    "Dark": "Темная",
    "Light": "Светлая",
    "System": "Системная",
}

# интерфейс → файл
LABEL_TO_THEME = {
    "Темная": "Dark",
    "Светлая": "Light",
    "Системная": "System",
}

LANGUAGE_TO_LABEL = {
    "ru": "Русский",
    "en": "English",
}

LABEL_TO_LANGUAGE = {
    "Русский": "ru",
    "English": "en",
}

SOUND_TO_LABEL = {
    "default": "По умолчанию",
}

LABEL_TO_SOUND = {
    "По умолчанию": "default",
}


class SettingsPage(ctk.CTkFrame):
    def __init__(
        self,
        master,
        version="beta v2.0.0",
        on_appearance_change=None,
        on_data_changed=None,
    ):
        super().__init__(master, fg_color="transparent")

        self.version = version

        # Кого звать, если поменялись цвета или данные.
        # Сама страница не знает, как перекрашивать приложение.
        self.on_appearance_change = on_appearance_change
        self.on_data_changed = on_data_changed

        # «Руки» (чтение/запись файла) и «данные» (словарь в памяти)
        self.settings = Settings()
        self.settings_data = self.settings.load()
        self.storage = Storage()

        # Отложенное сохранение для слайдера
        self._save_job = None

        # Прокрутка нужна, потому что при маленьком окне (1200x700)
        # карточки не влезают. Если влезают — полосы прокрутки не видно.
        self.container = ctk.CTkScrollableFrame(
            self,
            fg_color="transparent",
            corner_radius=0,
            scrollbar_button_color=theme.CARD,
            scrollbar_button_hover_color=theme.BORDER,
        )
        self.container.pack(fill="both", expand=True, padx=20, pady=(10, 10))

        # Две равные колонки
        self.container.grid_columnconfigure(0, weight=1)
        self.container.grid_columnconfigure(1, weight=1)

        # Ряд 1
        self.main_card = SettingsMainCard(
            self.container,
            startup=self.settings_data["startup"],
            minimize_to_tray=self.settings_data["minimize_to_tray"],
            notifications=self.settings_data["notifications"],
            language=LANGUAGE_TO_LABEL.get(self.settings_data["language"], "Русский"),
            on_startup_change=self.handle_startup,
            on_tray_change=self.handle_tray,
            on_notifications_change=self.handle_notifications,
            on_language_change=self.handle_language,
        )
        self.main_card.grid(row=0, column=0, padx=(0, 10), pady=(0, 10), sticky="nsew")

        self.appearance_card = SettingsAppearanceCard(
            self.container,
            theme_name=THEME_TO_LABEL.get(self.settings_data["theme"], "Темная"),
            scale=clamp_scale(self.settings_data["interface_scale"]),
            on_theme_change=self.handle_theme,
            on_accent_change=self.handle_accent,
            on_scale_change=self.handle_scale,
        )
        self.appearance_card.grid(row=0, column=1, padx=(10, 0), pady=(0, 10), sticky="nsew")

        # Ряд 2
        self.timers_card = SettingsTimers(
            self.container,
            sound=SOUND_TO_LABEL.get(self.settings_data["notification_sound"], "По умолчанию"),
            volume=self.settings_data["sound_volume"],
            notifications=self.settings_data["notifications"],
            on_sound_change=self.handle_sound,
            on_volume_change=self.handle_volume,
            on_notifications_change=self.handle_notifications,
        )
        self.timers_card.grid(row=1, column=0, padx=(0, 10), pady=(0, 10), sticky="nsew")

        self.data_card = SettingsDataCard(
            self.container,
            on_export=self.handle_export,
            on_import=self.handle_import,
            on_reset=self.handle_reset,
        )
        self.data_card.grid(row=1, column=1, padx=(10, 0), pady=(0, 10), sticky="nsew")

        # Ряд 3 — на всю ширину
        self.about_card = SettingsAboutCard(
            self.container,
            version=self.version,
            on_open_link=self.handle_open_link,
        )
        self.about_card.grid(row=2, column=0, columnspan=2, sticky="nsew")

    def destroy(self):
        # Отменяем отложенное сохранение, иначе оно сработает уже после уничтожения страницы
        if self._save_job is not None:
            self.after_cancel(self._save_job)
            self._save_job = None
        super().destroy()

    # ─── Основные настройки ───

    def handle_startup(self, value):
        self.settings_data["startup"] = bool(value)
        self.settings.save(self.settings_data)

    def handle_tray(self, value):
        self.settings_data["minimize_to_tray"] = bool(value)
        self.settings.save(self.settings_data)

    def handle_notifications(self, value):
        value = bool(value)
        self.settings_data["notifications"] = value
        self.settings.save(self.settings_data)

        # Переключатель есть в двух карточках — держим их в одинаковом положении.
        # select()/deselect() не вызывают command, поэтому рекурсии не будет.
        for switch in (
            self.main_card.notifications_switch,
            self.timers_card.show_notification_switch,
        ):
            if value:
                switch.select()
            else:
                switch.deselect()

    def handle_language(self, value):
        self.settings_data["language"] = LABEL_TO_LANGUAGE.get(value, "ru")
        self.settings.save(self.settings_data)

    # ─── Внешний вид ───

    def handle_theme(self, value):
        self.settings_data["theme"] = LABEL_TO_THEME.get(value, "Dark")
        self.settings.save(self.settings_data)
        self.notify_appearance()

    def handle_accent(self, color):
        self.settings_data["accent_color"] = color
        self.settings.save(self.settings_data)
        self.notify_appearance()

    def handle_scale(self, step):
        current = clamp_scale(self.settings_data["interface_scale"])
        new_value = clamp_scale(current + step * SCALE_STEP)
        if new_value == current:
            return
        self.settings_data["interface_scale"] = new_value
        self.settings.save(self.settings_data)

        self.appearance_card.set_scale(new_value)
        ctk.set_widget_scaling(new_value / 100)

    def notify_appearance(self):
        if self.on_appearance_change is not None:
            self.on_appearance_change()

    # ─── Таймеры ───

    def handle_sound(self, value):
        self.settings_data["notification_sound"] = LABEL_TO_SOUND.get(value, "default")
        self.settings.save(self.settings_data)

    def handle_volume(self, value):
        self.settings_data["sound_volume"] = int(value)
        # Слайдер зовёт обработчик на каждый пиксель движения.
        # Сохраняем с задержкой, чтобы не писать файл сотню раз подряд.
        self.save_soon()

    # ─── Данные ───

    def handle_export(self):
        path = filedialog.asksaveasfilename(
            parent=self.winfo_toplevel(),
            title="Экспорт истории",
            defaultextension=".json",
            initialfile="rp_plus_history.json",
            filetypes=[("JSON", "*.json"), ("Все файлы", "*.*")],
        )
        if not path:
            return

        records = self.storage.load()
        try:
            with open(path, "w", encoding="utf-8") as file:
                json.dump(records, file, ensure_ascii=False, indent=2)
        except OSError as error:
            messagebox.showerror(
                "Экспорт не удался", f"Не удалось записать файл:\n{error}", parent=self
            )
            return

        messagebox.showinfo("Экспорт", f"Сохранено записей: {len(records)}", parent=self)

    def handle_import(self):
        path = filedialog.askopenfilename(
            parent=self.winfo_toplevel(),
            title="Импорт истории",
            filetypes=[("JSON", "*.json"), ("Все файлы", "*.*")],
        )
        if not path:
            return

        try:
            with open(path, encoding="utf-8") as file:
                data = json.load(file)
        except (OSError, json.JSONDecodeError) as error:
            messagebox.showerror("Импорт не удался", f"Файл не читается:\n{error}", parent=self)
            return

        if not is_valid_history(data):
            messagebox.showerror(
                "Импорт не удался",
                "Файл не похож на историю RP+.\n"
                "Ожидается список записей с полями date, reason, amount.",
                parent=self,
            )
            return

        current_count = len(self.storage.load())
        if not messagebox.askyesno(
            "Импорт",
            f"Заменить текущую историю ({current_count} записей) "
            f"на импортированную ({len(data)} записей)?",
            parent=self,
        ):
            return

        try:
            self.storage.backup()
            self.storage.save_all(data)
        except OSError as error:
            messagebox.showerror("Импорт не удался", f"Не удалось сохранить:\n{error}", parent=self)
            return

        self.notify_data_changed()
        messagebox.showinfo("Импорт", f"Загружено записей: {len(data)}", parent=self)

    def handle_reset(self):
        count = len(self.storage.load())
        if not messagebox.askyesno(
            "Сброс данных",
            f"Удалить всю историю ({count} записей)?\n\n"
            "Перед удалением будет создана резервная копия history.backup.json.",
            icon="warning",
            parent=self,
        ):
            return

        try:
            backup_path = self.storage.backup()
            self.storage.save_all([])
        except OSError as error:
            messagebox.showerror("Сброс не удался", f"Не удалось сохранить:\n{error}", parent=self)
            return

        self.notify_data_changed()
        messagebox.showinfo("Сброс", f"История очищена.\nКопия: {backup_path}", parent=self)

    def notify_data_changed(self):
        if self.on_data_changed is not None:
            self.on_data_changed()

    # ─── О приложении ───

    def handle_open_link(self):
        webbrowser.open(GITHUB_URL)

    # ─── Сохранение ───

    def save_soon(self, delay=300):
        if self._save_job is not None:
            self.after_cancel(self._save_job)
        self._save_job = self.after(delay, self.save_now)

    def save_now(self):
        self._save_job = None
        self.settings.save(self.settings_data)
