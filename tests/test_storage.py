import json
from pathlib import Path

from core.storage import Storage, is_valid_history


def test_load_missing_file_returns_empty(tmp_path):
    storage = Storage(tmp_path / "history.json")

    assert storage.load() == []


def test_add_persists_record_and_updates_balance(tmp_path):
    storage = Storage(tmp_path / "history.json")

    storage.add("01.01.2026", "Зарплата", "1000")
    storage.add("02.01.2026", "Подарок", "500")

    records = storage.load()
    assert len(records) == 2
    assert records[0] == {"date": "01.01.2026", "reason": "Зарплата", "amount": "1000"}
    assert storage.total_balance() == 1500


def test_load_invalid_json_returns_empty(tmp_path):
    path = tmp_path / "history.json"
    path.write_text("{not json", encoding="utf-8")

    assert Storage(path).load() == []


def test_save_all_replaces_file(tmp_path):
    path = tmp_path / "history.json"
    storage = Storage(path)
    storage.add("01.01.2026", "Старое", "1")

    storage.save_all([{"date": "02.02.2026", "reason": "Новое", "amount": "42"}])

    assert storage.load() == [{"date": "02.02.2026", "reason": "Новое", "amount": "42"}]
    assert not (tmp_path / "history.json.tmp").exists()


def test_backup_keeps_previous_file(tmp_path):
    path = tmp_path / "history.json"
    storage = Storage(path)
    storage.add("01.01.2026", "Зарплата", "1000")

    backup_path = storage.backup()

    assert backup_path is not None
    assert backup_path == str(tmp_path / "history.backup.json")
    assert json.loads(Path(backup_path).read_text(encoding="utf-8")) == storage.load()


def test_backup_without_file_returns_none(tmp_path):
    assert Storage(tmp_path / "history.json").backup() is None


def test_is_valid_history_accepts_proper_records():
    assert is_valid_history([{"date": "01.01.2026", "reason": "Зарплата", "amount": "1000"}])
    assert is_valid_history([])


def test_is_valid_history_rejects_wrong_shapes():
    assert not is_valid_history({"date": "01.01.2026"})
    assert not is_valid_history(["строка"])
    assert not is_valid_history([{"date": "01.01.2026", "reason": "Зарплата"}])
    assert not is_valid_history([{"date": "01.01.2026", "reason": "Зарплата", "amount": "abc"}])
    assert not is_valid_history([{"date": 1, "reason": "Зарплата", "amount": "1000"}])
