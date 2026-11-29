# RP+ — project instructions

## What this is

RP+ is a local-only desktop application for tracking deposits and balance. It is built with Python 3.14 and CustomTkinter. There is no backend, no network access, and no telemetry. Data is stored in JSON files next to the application.

## Architecture

```text
main.py              entry point
app.py               main window, page routing, composition root
core/
  resources.py       resource_path() for dev and PyInstaller builds
  settings.py        Settings: load/save settings.json, defaults, first run
  storage.py         Storage: load/add records, total balance from history.json
  theme.py           color palette constants
components/          reusable widgets (navbar, forms, cards, panels)
pages/               top-level pages composed by App
windows/             modal windows (welcome, error)
assets/              icons, screenshots, images
```

Dependencies flow one way: `pages` and `windows` use `components` and `core`; `components` use `core`; `core` does not import UI modules.

## Conventions

- UI text is in Russian. Keep the existing tone and wording.
- Use colors from `core/theme.py`. Do not hardcode hex colors in widgets.
- Load assets through `core/resources.py:resource_path()` so PyInstaller builds keep working.
- Use absolute imports from the project root: `from core.theme import ...`, `from components.navbar import ...`.
- `history.json` and `settings.json` are runtime data. Never commit them, never add them to fixtures with real data.
- Settings keys must be added to `DEFAULT_SETTINGS` in `core/settings.py`; `Settings.load()` merges missing keys for older files.
- Validate user input before writing it. Amounts are stored as strings in `history.json`; keep that format unless you migrate existing data.
- Do not block the Tk event loop with network, file, or long-running work. Use `after()` or a background thread and marshal results back to the UI thread.
- Close windows and release image references correctly; Tk does not keep `PhotoImage` objects alive for you.

## Commands

```sh
uv sync                       # create .venv and install dependencies
uv run python main.py         # run the app
uv run ruff format .          # format
uv run ruff check .           # lint
uv run ruff check --fix .     # apply safe lint fixes
uv run pyright                # typecheck
uv run pytest                 # tests
make check                    # format check + lint + typecheck + tests
```

The legacy `venv/` directory and `requirements.txt` are kept for compatibility. `pyproject.toml` is the source of truth. After changing dependencies:

```sh
uv lock
uv export --no-dev --no-hashes -o requirements.txt
```

## Definition of done

- [ ] `uv run ruff format .` and `uv run ruff check .` pass for touched files.
- [ ] `uv run pyright` passes for touched modules.
- [ ] `uv run pytest` passes.
- [ ] UI changes were launched and checked manually.
- [ ] No runtime data (`history.json`, `settings.json`), secrets, or build output is committed.
- [ ] New behavior has a test where it is testable without a display.

## Do not

- Add network calls, analytics, or auto-update logic without an explicit request.
- Rewrite `history.json` / `settings.json` formats without a migration and a backup path.
- Change the visual design system by adding one-off colors or fonts.
- Commit `venv/`, `.venv/`, `build/`, `dist/`, `__pycache__/`, or generated `.spec` files.
