import customtkinter as ctk

from core import theme


class SettingsAboutCard(ctk.CTkFrame):
    def __init__(self, master, version="beta v2.0.0", on_open_link=None):
        super().__init__(
            master, fg_color=theme.CARD, corner_radius=20, border_width=1, border_color=theme.BORDER
        )

        # Сюда страница передаёт свою функцию. Карточка её только вызывает.
        self.on_open_link = on_open_link

        self.header = ctk.CTkFrame(self, fg_color="transparent")
        self.header.pack(fill="x", padx=20, pady=15)

        self.header_icon = ctk.CTkLabel(
            self.header,
            text="ⓘ",
            font=("Arial", 22),
            text_color=theme.ACCENT,
            width=40,
            anchor="center",
        )
        self.header_icon.pack(side="left", padx=(0, 10))

        self.title_frame = ctk.CTkFrame(self.header, fg_color="transparent")
        self.title_frame.pack(side="left")

        self.header_title = ctk.CTkLabel(
            self.title_frame,
            text="О приложении",
            text_color=theme.TEXT,
            font=("Arial", 16, "bold"),
            anchor="w",
        )
        self.header_title.pack(anchor="w")

        self.header_subtitle = ctk.CTkLabel(
            self.title_frame,
            text="RP+ — современное приложение для управления вашими возможностями.",
            text_color=theme.TEXT_MUTED,
            font=("Arial", 12),
            anchor="w",
        )
        self.header_subtitle.pack(anchor="w")

        self.right_frame = ctk.CTkFrame(self.header, fg_color="transparent")
        self.right_frame.pack(side="right")

        self.version_label = ctk.CTkLabel(
            self.right_frame,
            text=f"Версия: {version}",
            text_color=theme.TEXT,
            font=("Arial", 13),
        )
        self.version_label.pack(side="left", padx=(0, 10))

        self.link_btn = ctk.CTkButton(
            self.right_frame,
            text="↗",
            width=34,
            height=34,
            corner_radius=10,
            fg_color="transparent",
            hover_color=theme.BORDER,
            text_color=theme.TEXT_MUTED,
            border_width=1,
            border_color=theme.BORDER,
            font=("Arial", 16),
            command=self.open_link,
        )
        self.link_btn.pack(side="left")

    def open_link(self):
        if self.on_open_link is not None:
            self.on_open_link()
