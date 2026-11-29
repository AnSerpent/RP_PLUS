import customtkinter as ctk
from PIL import Image

from core import theme
from core.resources import resource_path


class SettingsAppearanceCard(ctk.CTkFrame):
    def __init__(
        self,
        master,
        theme_name="Темная",
        scale=100,
        on_theme_change=None,
        on_accent_change=None,
        on_scale_change=None,
    ):
        super().__init__(
            master, fg_color=theme.CARD, corner_radius=20, border_width=1, border_color=theme.BORDER
        )

        # Сюда страница передаёт свои функции. Карточка их только вызывает.
        self.on_theme_change = on_theme_change
        self.on_accent_change = on_accent_change
        self.on_scale_change = on_scale_change

        self.header = ctk.CTkFrame(self, fg_color="transparent")
        self.header.pack(fill="x", padx=20, pady=(15, 15))

        self.header_image = ctk.CTkImage(
            light_image=Image.open(resource_path("assets/appearance.png")),
            dark_image=Image.open(resource_path("assets/appearance.png")),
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
            text="Внешний вид",
            text_color=theme.TEXT,
            font=("Arial", 16, "bold"),
            anchor="w",
        )
        self.header_title.pack(anchor="w")

        self.header_subtitle = ctk.CTkLabel(
            self.title_frame,
            text="Настройте внешний вид",
            text_color=theme.TEXT_MUTED,
            font=("Arial", 12),
            anchor="w",
        )
        self.header_subtitle.pack(anchor="w")

        self.theme_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.theme_frame.pack(fill="x", padx=15)

        self.theme_label = ctk.CTkLabel(
            self.theme_frame, text="Тема оформления", text_color=theme.TEXT, font=("Arial", 14)
        )
        self.theme_label.pack(side="left")

        # ─── Тема ───
        self.theme_segment = ctk.CTkSegmentedButton(
            self.theme_frame,
            values=["Темная", "Светлая", "Системная"],
            command=self.change_theme,
            corner_radius=20,
            text_color=theme.TEXT,
            fg_color=theme.PANEL,
            selected_color=theme.ACCENT,
            selected_hover_color=theme.ACCENT_HOVER,
            unselected_color=theme.PANEL,
            unselected_hover_color=theme.ACCENT_HOVER,
        )
        self.theme_segment.set(theme_name)
        self.theme_segment.pack(side="right", fill="x", padx=(15, 0), pady=15, ipadx=5, ipady=5)

        # ─── Акцентный цвет ───
        self.accent_color_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.accent_color_frame.pack(fill="x", padx=15, pady=(10, 15))

        self.accent_color_label = ctk.CTkLabel(
            self.accent_color_frame,
            text="Акцентный цвет",
            font=("Arial", 14),
            text_color=theme.TEXT,
        )
        self.accent_color_label.pack(side="left")

        self.colors_frame = ctk.CTkFrame(self.accent_color_frame, fg_color="transparent")
        self.colors_frame.pack(side="right")

        self.colors = list(theme.ACCENT_PRESETS)
        for color in self.colors:
            color_button = ctk.CTkButton(
                self.colors_frame,
                text="",
                width=28,
                height=28,
                corner_radius=14,
                fg_color=color,
                hover_color=color,
                border_width=2,
                border_color=theme.BORDER,
                command=lambda c=color: self.change_accent(c),
            )
            color_button.pack(side="left", padx=4)

        self.reset_color_btn = ctk.CTkButton(
            self.colors_frame,
            text="×",
            width=28,
            height=28,
            corner_radius=14,
            fg_color="transparent",
            text_color=theme.TEXT_MUTED,
            hover_color=theme.BORDER,
            border_width=1,
            border_color=theme.BORDER,
            command=lambda: self.change_accent(theme.ACCENT),
        )
        self.reset_color_btn.pack(side="left", padx=4)

        # ─── Размер интерфейса ───
        self.size_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.size_frame.pack(fill="x", padx=15, pady=(10, 15))

        self.size_label = ctk.CTkLabel(
            self.size_frame, text="Размер интерфейса", font=("Arial", 14), text_color=theme.TEXT
        )
        self.size_label.pack(side="left")

        # Общий контейнер (тёмная капсула)
        self.size_controls = ctk.CTkFrame(
            self.size_frame,
            fg_color=theme.PANEL,
            corner_radius=15,
            border_width=1,
            border_color=theme.BORDER,
        )
        self.size_controls.pack(side="right")

        # Кнопка "минус" (отдельная капсула)
        self.minus_btn = ctk.CTkButton(
            self.size_controls,
            text="−",
            width=30,
            height=30,
            corner_radius=10,
            fg_color=theme.CARD,  # ← тёмный фон
            text_color=theme.ACCENT,  # ← синий символ
            hover_color=theme.BORDER,
            border_width=1,
            border_color=theme.BORDER,
            command=self.decrease_scale,
        )
        self.minus_btn.pack(side="left", padx=(5, 0), pady=5)

        # Число
        self.scale_label = ctk.CTkLabel(
            self.size_controls, text=f"{scale}%", font=("Arial", 14), text_color=theme.TEXT
        )
        self.scale_label.pack(side="left", padx=10, pady=5)

        # Кнопка "плюс" (отдельная капсула)
        self.plus_btn = ctk.CTkButton(
            self.size_controls,
            text="+",
            width=30,
            height=30,
            corner_radius=10,
            fg_color=theme.CARD,  # ← тёмный фон
            text_color=theme.ACCENT,  # ← синий символ
            hover_color=theme.BORDER,
            border_width=1,
            border_color=theme.BORDER,
            command=self.increase_scale,
        )
        self.plus_btn.pack(side="left", padx=(0, 5), pady=5)

    # Каждый метод только сообщает наружу: «значение изменилось».
    # Что с ним делать — решает страница.

    def change_theme(self, value):
        if self.on_theme_change is not None:
            self.on_theme_change(value)

    def change_accent(self, color):
        if self.on_accent_change is not None:
            self.on_accent_change(color)

    def decrease_scale(self):
        if self.on_scale_change is not None:
            self.on_scale_change(-1)

    def increase_scale(self):
        if self.on_scale_change is not None:
            self.on_scale_change(+1)

    def set_scale(self, percent):
        """Показать новое значение размера интерфейса."""
        self.scale_label.configure(text=f"{percent}%")
