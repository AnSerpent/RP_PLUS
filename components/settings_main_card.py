import customtkinter as ctk
from PIL import Image

from core import theme
from core.resources import resource_path


class SettingsMainCard(ctk.CTkFrame):
    def __init__(
        self,
        master,
        startup=False,
        minimize_to_tray=False,
        notifications=True,
        language="Русский",
        on_startup_change=None,
        on_tray_change=None,
        on_notifications_change=None,
        on_language_change=None,
    ):
        super().__init__(
            master, fg_color=theme.CARD, corner_radius=20, border_width=1, border_color=theme.BORDER
        )

        # Сюда страница передаёт свои функции. Карточка их только вызывает.
        self.on_startup_change = on_startup_change
        self.on_tray_change = on_tray_change
        self.on_notifications_change = on_notifications_change
        self.on_language_change = on_language_change

        self.header = ctk.CTkFrame(self, fg_color="transparent")
        self.header.pack(fill="x", padx=20, pady=(15, 15))

        self.header_image = ctk.CTkImage(
            light_image=Image.open(resource_path("assets/settings.png")),
            dark_image=Image.open(resource_path("assets/settings.png")),
            size=(40, 40),
        )

        self.header_image_label = ctk.CTkLabel(
            self.header, image=self.header_image, text="", fg_color="transparent"
        )
        self.header_image_label.pack(side="left", padx=(0, 10))

        self.title_frame = ctk.CTkFrame(self.header, fg_color="transparent")
        self.title_frame.pack(side="left")

        self.header_title = ctk.CTkLabel(
            self.title_frame,
            text="Основные настройки",
            text_color=theme.TEXT,
            font=("Arial", 16, "bold"),
            anchor="w",
        )
        self.header_title.pack(anchor="w")

        self.header_subtitle = ctk.CTkLabel(
            self.title_frame,
            text="Базовые параметры приложения",
            text_color=theme.TEXT_MUTED,
            font=("Arial", 12),
            anchor="w",
        )
        self.header_subtitle.pack(anchor="w")

        self.startup_switch = ctk.CTkSwitch(
            self,
            text="Запуск при старте системы",
            font=("Arial", 14),
            text_color=theme.TEXT,
            command=self.toggle_startup,
        )
        self.startup_switch.pack(fill="x", padx=20, pady=(20, 0))

        self.tray_switch = ctk.CTkSwitch(
            self,
            text="Сворачивание в трей",
            font=("Arial", 14),
            text_color=theme.TEXT,
            command=self.toggle_tray,
        )
        self.tray_switch.pack(fill="x", padx=20, pady=(10, 0))

        self.notifications_switch = ctk.CTkSwitch(
            self,
            text="Уведомления",
            font=("Arial", 14),
            text_color=theme.TEXT,
            command=self.toggle_notifications,
        )
        self.notifications_switch.pack(fill="x", padx=20, pady=(10, 0))

        # Начальные значения (их передаёт страница при создании карточки)
        if startup:
            self.startup_switch.select()
        if minimize_to_tray:
            self.tray_switch.select()
        if notifications:
            self.notifications_switch.select()

        # Разделитель
        self.divider = ctk.CTkFrame(self, height=1, fg_color=theme.BORDER)
        self.divider.pack(fill="x", padx=20, pady=15)

        # Язык
        self.lang_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.lang_frame.pack(fill="x", padx=20, pady=(0, 20))

        self.lang_label = ctk.CTkLabel(
            self.lang_frame, text="Язык интерфейса", font=("Arial", 14), text_color=theme.TEXT
        )
        self.lang_label.pack(side="left")

        self.lang_menu = ctk.CTkOptionMenu(
            self.lang_frame,
            values=["Русский", "English"],
            command=self.change_language,
            fg_color=theme.PANEL,
            width=150,
        )
        self.lang_menu.set(language)
        self.lang_menu.pack(side="right")

    # Каждый метод только сообщает наружу: «значение изменилось».
    # Что с ним делать — решает страница.

    def change_language(self, value):
        if self.on_language_change is not None:
            self.on_language_change(value)

    def toggle_startup(self):
        if self.on_startup_change is not None:
            self.on_startup_change(bool(self.startup_switch.get()))

    def toggle_tray(self):
        if self.on_tray_change is not None:
            self.on_tray_change(bool(self.tray_switch.get()))

    def toggle_notifications(self):
        if self.on_notifications_change is not None:
            self.on_notifications_change(bool(self.notifications_switch.get()))
