import json

from core.settings import DEFAULT_SETTINGS, Settings


def test_load_returns_defaults_when_file_is_missing(tmp_path):
    settings = Settings(tmp_path / "settings.json")

    assert settings.load() == DEFAULT_SETTINGS


def test_load_merges_missing_keys_for_old_files(tmp_path):
    path = tmp_path / "settings.json"
    path.write_text(json.dumps({"theme": "Light"}), encoding="utf-8")

    data = Settings(path).load()

    assert data["theme"] == "Light"
    assert data["language"] == "ru"
    assert data["interface_scale"] == 100


def test_mark_first_run_done_persists_flag(tmp_path):
    settings = Settings(tmp_path / "settings.json")

    assert settings.is_first_run() is True

    settings.mark_first_run_done()

    assert settings.is_first_run() is False
    assert (
        json.loads((tmp_path / "settings.json").read_text(encoding="utf-8"))["first_run"] is False
    )
