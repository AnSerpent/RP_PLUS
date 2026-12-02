"""Уведомление внутри окна приложения.

Запасной вариант на случай, когда системная плашка не показалась:
нет разрешения, включён «Не беспокоить», платформа не поддерживается.
"""

import customtkinter as ctk

from core import theme
from core.notifications import notifications_allowed, send_system_notification


class Toast(ctk.CTkFrame):
    """Карточка в правом нижнем углу окна. Исчезает сама."""

    _current = None

    def __init__(self, master, title, body, duration=4000):
        root = master.winfo_toplevel()

        # Одновременно показываем только одну карточку
        if Toast._current is not None and Toast._current.winfo_exists():
            Toast._current.destroy()

        super().__init__(
            root,
            fg_color=theme.CARD,
            corner_radius=14,
            border_width=1,
            border_color=theme.ACCENT,
        )

        self.icon = ctk.CTkLabel(self, text="🔔", font=("Arial", 18), text_color=theme.ACCENT)
        self.icon.pack(side="left", padx=(15, 10), pady=14)

        self.text_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.text_frame.pack(side="left", padx=(0, 18), pady=12)

        self.title_label = ctk.CTkLabel(
            self.text_frame,
            text=title,
            font=("Arial", 13, "bold"),
            text_color=theme.TEXT,
            anchor="w",
        )
        self.title_label.pack(anchor="w")

        self.body_label = ctk.CTkLabel(
            self.text_frame,
            text=body,
            font=("Arial", 12),
            text_color=theme.TEXT_MUTED,
            anchor="w",
            justify="left",
            wraplength=260,
        )
        self.body_label.pack(anchor="w")

        self.place(relx=1.0, rely=1.0, x=-20, y=-20, anchor="se")

        Toast._current = self
        self.after(duration, self.dismiss)

    def dismiss(self):
        if Toast._current is self:
            Toast._current = None
        if self.winfo_exists():
            self.destroy()


def notify_user(parent, title, body, settings_data=None, duration=4000):
    """Показать уведомление: сначала системное, при неудаче — карточку в окне.

    Возвращает False, если уведомления выключены в настройках.
    """
    if not notifications_allowed(settings_data):
        return False

    if send_system_notification(title, body):
        return True

    Toast(parent, title, body, duration)
    return True
