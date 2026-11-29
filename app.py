import customtkinter as ctk
import darkdetect

from components.navbar import Navbar
from core import theme
from core.resources import resource_path
from core.settings import Settings, clamp_scale
from pages.advanced_page import AdvancedPage
from pages.deposit_page import DepositPage
from pages.settings_page import SettingsPage
from pages.timers_page import TimersPage
from windows.welcome_window import WelcomeWindow


class App(ctk.CTk):
    def __init__(self):
        # Настройки читаем до создания окна: от них зависит цвет фона
        self.settings = Settings()
        self.settings_data = self.settings.load()

        self.version = "beta v2.0.0"
        self.current_page_name = "deposit"
        self._rebuild_scheduled = False

        theme.configure(self._resolve_palette(), self.settings_data["accent_color"])

        super().__init__(fg_color=theme.BG)

        ctk.set_appearance_mode(self._appearance_mode())
        ctk.set_widget_scaling(clamp_scale(self.settings_data["interface_scale"]) / 100)

        self._apply_icon()

        self.title("RP+")
        self.geometry("1400x800")
        self.minsize(1200, 700)

        self._build_layout()

        if self.settings.is_first_run():
            self.after(100, self.show_welcome)

    # ─── Тема ───

    def _resolve_palette(self):
        """Возвращает "dark" или "light" с учётом системной темы."""
        mode = self.settings_data.get("theme", "Dark")
        if mode == "Light":
            return "light"
        if mode == "System":
            return "light" if darkdetect.theme() == "Light" else "dark"
        return "dark"

    def _appearance_mode(self):
        """Режим для встроенных виджетов CustomTkinter: light, dark или system."""
        mode = self.settings_data.get("theme", "Dark")
        if mode == "Light":
            return "light"
        if mode == "System":
            return "system"
        return "dark"

    def schedule_appearance_update(self):
        """Вызывается страницей настроек после смены темы или акцента."""
        if self._rebuild_scheduled:
            return
        self._rebuild_scheduled = True
        # Через after: нельзя уничтожать страницу, пока её метод ещё выполняется
        self.after(0, self._rebuild_ui)

    def _rebuild_ui(self):
        """Пересобирает интерфейс с новыми цветами."""
        self._rebuild_scheduled = False

        self.settings_data = self.settings.load()
        theme.configure(self._resolve_palette(), self.settings_data["accent_color"])
        ctk.set_appearance_mode(self._appearance_mode())
        ctk.set_widget_scaling(clamp_scale(self.settings_data["interface_scale"]) / 100)

        self.navbar.destroy()
        self.footer.destroy()
        self.content_frame.destroy()

        self.configure(fg_color=theme.BG)
        self._build_layout()

    # ─── Иконка ───

    def _apply_icon(self):
        """Иконка необязательна: если её не удалось загрузить, приложение работает дальше."""
        try:
            # Windows
            self.iconbitmap(resource_path("assets/icon_wbg.ico"))
        except Exception:  # noqa: BLE001
            try:
                # macOS / Linux
                from PIL import Image, ImageTk

                # Ссылку надо хранить: иначе Tk соберёт картинку сборщиком мусора
                self._icon_image = ImageTk.PhotoImage(Image.open(resource_path("assets/icon.png")))
                self.iconphoto(True, self._icon_image)  # type: ignore[arg-type]
            except Exception:  # noqa: BLE001
                self._icon_image = None

    # ─── Каркас окна ───

    def _build_layout(self):
        self.navbar = Navbar(self, on_tab_change=self.handle_tab_change)
        self.navbar.pack(anchor="n", padx=10, pady=(15, 0), ipady=10)

        # Нижняя полоса для версии
        self.footer = ctk.CTkFrame(self, fg_color="transparent", height=12, corner_radius=0)
        self.footer.pack(side="bottom", fill="x", padx=12, pady=(0, 5))
        self.footer.pack_propagate(False)

        self.version_label = ctk.CTkLabel(
            self.footer,
            text=self.version,
            font=("Arial", 11),
            fg_color="transparent",
            text_color=theme.TEXT_MUTED,
        )
        self.version_label.pack(side="right", anchor="center")

        # Контейнер страниц
        self.content_frame = ctk.CTkFrame(self, fg_color="transparent", corner_radius=0)
        self.content_frame.pack(fill="both", expand=True)

        self._build_pages()
        self.show_page(self.current_page_name)

    def _build_pages(self):
        self.deposit_page = DepositPage(self.content_frame)
        self.timers_page = TimersPage(self.content_frame)
        self.advanced_page = AdvancedPage(self.content_frame)
        self.settings_page = SettingsPage(
            self.content_frame,
            version=self.version,
            on_appearance_change=self.schedule_appearance_update,
            on_data_changed=self.refresh_data,
        )

        self.pages = {
            "deposit": self.deposit_page,
            "timers": self.timers_page,
            "extended": self.advanced_page,
            "settings": self.settings_page,
        }

    # ─── Страницы ───

    def handle_tab_change(self, tab_name):
        self.show_page(tab_name)

    def show_page(self, name):
        self.current_page_name = name
        for page in self.pages.values():
            page.pack_forget()

        self.pages[name].pack(fill="both", expand=True)
        self.navbar.set_active(name)

    def refresh_data(self):
        """Вызывается страницей настроек после импорта или сброса истории."""
        self.deposit_page.reload()

    def show_welcome(self):
        WelcomeWindow(self)
        self.mark_first_run_done()

    def mark_first_run_done(self):
        self.settings_data["first_run"] = False
        self.settings.save(self.settings_data)
