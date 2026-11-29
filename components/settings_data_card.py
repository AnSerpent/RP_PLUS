import customtkinter as ctk

from core import theme


class SettingsDataCard(ctk.CTkFrame):
    def __init__(self, master, on_export=None, on_import=None, on_reset=None):
        super().__init__(
            master, fg_color=theme.CARD, corner_radius=20, border_width=1, border_color=theme.BORDER
        )

        # Сюда страница передаёт свои функции. Карточка их только вызывает.
        self.on_export = on_export
        self.on_import = on_import
        self.on_reset = on_reset

        self.header = ctk.CTkFrame(self, fg_color="transparent")
        self.header.pack(fill="x", padx=20, pady=(15, 15))

        self.header_icon = ctk.CTkLabel(
            self.header,
            text="🗄",
            font=("Arial", 24),
            text_color=theme.ACCENT,
            width=40,
            anchor="center",
        )
        self.header_icon.pack(side="left", padx=(0, 10))

        self.title_frame = ctk.CTkFrame(self.header, fg_color="transparent")
        self.title_frame.pack(side="left")

        self.header_title = ctk.CTkLabel(
            self.title_frame,
            text="Данные",
            text_color=theme.TEXT,
            font=("Arial", 16, "bold"),
            anchor="w",
        )
        self.header_title.pack(anchor="w")

        self.header_subtitle = ctk.CTkLabel(
            self.title_frame,
            text="Управление данными приложения",
            text_color=theme.TEXT_MUTED,
            font=("Arial", 12),
            anchor="w",
        )
        self.header_subtitle.pack(anchor="w")

        self.buttons_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.buttons_frame.pack(fill="x", padx=20, pady=(30, 20))

        self.export_btn = ctk.CTkButton(
            self.buttons_frame,
            text="⬇  Экспорт данных",
            font=("Arial", 14),
            height=44,
            corner_radius=12,
            fg_color=theme.ACCENT,
            hover_color=theme.ACCENT_HOVER,
            text_color=theme.TEXT,
            command=self.export_data,
        )
        self.export_btn.pack(side="left", expand=True, fill="x", padx=(0, 5))

        self.import_btn = ctk.CTkButton(
            self.buttons_frame,
            text="⬆  Импорт данных",
            font=("Arial", 14),
            height=44,
            corner_radius=12,
            fg_color=theme.PANEL,
            hover_color=theme.BORDER,
            text_color=theme.TEXT,
            border_width=1,
            border_color=theme.BORDER,
            command=self.import_data,
        )
        self.import_btn.pack(side="left", expand=True, fill="x", padx=5)

        self.reset_btn = ctk.CTkButton(
            self.buttons_frame,
            text="🗑  Сброс данных",
            font=("Arial", 14),
            height=44,
            corner_radius=12,
            fg_color=theme.PANEL,
            hover_color=theme.BORDER,
            text_color=theme.ERROR,
            border_width=1,
            border_color=theme.ERROR_BORDER,
            command=self.reset_data,
        )
        self.reset_btn.pack(side="left", expand=True, fill="x", padx=(5, 0))

    # Каждый метод только сообщает наружу: «нажали кнопку».
    # Что с ним делать — решает страница.

    def export_data(self):
        if self.on_export is not None:
            self.on_export()

    def import_data(self):
        if self.on_import is not None:
            self.on_import()

    def reset_data(self):
        if self.on_reset is not None:
            self.on_reset()
