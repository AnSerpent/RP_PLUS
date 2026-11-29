import customtkinter as ctk
from PIL import Image

from core import theme
from core.resources import resource_path


class SettingsTimers(ctk.CTkFrame):
    def __init__(
        self,
        master,
        sound="По умолчанию",
        volume=70,
        notifications=False,
        on_sound_change=None,
        on_volume_change=None,
        on_notifications_change=None,
    ):
        super().__init__(
            master, fg_color=theme.CARD, corner_radius=20, border_width=1, border_color=theme.BORDER
        )

        # Сюда страница передаёт свои функции. Карточка их только вызывает.
        self.on_sound_change = on_sound_change
        self.on_volume_change = on_volume_change
        self.on_notifications_change = on_notifications_change

        self.header = ctk.CTkFrame(self, fg_color="transparent")
        self.header.pack(fill="x", padx=15, pady=(15, 5))

        self.header_image = ctk.CTkImage(
            light_image=Image.open(resource_path("assets/timer.png")),
            dark_image=Image.open(resource_path("assets/timer.png")),
            size=(40, 40),
        )

        self.header_image_label = ctk.CTkLabel(
            self.header, image=self.header_image, text="", fg_color="transparent"
        )
        self.header_image_label.pack(side="left", padx=(0, 10))

        self.header_label_frame = ctk.CTkFrame(self.header, fg_color="transparent")
        self.header_label_frame.pack(side="left")

        self.header_title = ctk.CTkLabel(
            self.header_label_frame,
            text="Таймеры",
            text_color=theme.TEXT,
            font=("Arial", 16, "bold"),
            anchor="w",
        )
        self.header_title.pack(anchor="w")

        self.header_subtitle = ctk.CTkLabel(
            self.header_label_frame,
            text="Настройка таймеров и уведомлений",
            text_color=theme.TEXT_MUTED,
            font=("Arial", 12),
            anchor="w",
        )
        self.header_subtitle.pack(anchor="w")

        self.notification_sound_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.notification_sound_frame.pack(fill="x", padx=15, pady=5)

        self.notification_sound_label = ctk.CTkLabel(
            self.notification_sound_frame,
            text="Звук уведомления",
            text_color=theme.TEXT,
            font=("Arial", 14),
        )
        self.notification_sound_label.pack(side="left")

        self.notification_sound_option = ctk.CTkOptionMenu(
            self.notification_sound_frame,
            values=["По умолчанию"],
            command=self.change_notification_sound,
            fg_color=theme.PANEL,
            width=150,
        )
        self.notification_sound_option.set(sound)
        self.notification_sound_option.pack(side="right")

        self.sound_volume_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.sound_volume_frame.pack(fill="x", padx=15, pady=5)

        self.sound_volume_label = ctk.CTkLabel(
            self.sound_volume_frame,
            text="Громкость звука",
            text_color=theme.TEXT,
            font=("Arial", 14),
        )
        self.sound_volume_label.pack(side="left")

        self.sound_volume_slider = ctk.CTkSlider(
            self.sound_volume_frame,
            from_=0,
            to=100,
            command=self.change_volume,
            fg_color=theme.PANEL,
            progress_color=theme.ACCENT,
        )
        self.sound_volume_slider.set(volume)
        self.sound_volume_slider.pack(side="right", fill="x", expand=True)

        self.show_notification_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.show_notification_frame.pack(fill="x", padx=15, pady=(5, 15))

        self.show_notification_label = ctk.CTkLabel(
            self.show_notification_frame,
            text="Показывать уведомления",
            text_color=theme.TEXT,
            font=("Arial", 14),
        )
        self.show_notification_label.pack(side="left")

        self.show_notification_switch = ctk.CTkSwitch(
            self.show_notification_frame, text="", command=self.toggle_notifications
        )
        self.show_notification_switch.pack(side="right")

        # Начальные значения (их передаёт страница при создании карточки)
        if notifications:
            self.show_notification_switch.select()

    # Каждый метод только сообщает наружу: «значение изменилось».
    # Что с ним делать — решает страница.

    def change_notification_sound(self, value):
        if self.on_sound_change is not None:
            self.on_sound_change(value)

    def change_volume(self, value):
        if self.on_volume_change is not None:
            self.on_volume_change(int(value))

    def toggle_notifications(self):
        if self.on_notifications_change is not None:
            self.on_notifications_change(bool(self.show_notification_switch.get()))
