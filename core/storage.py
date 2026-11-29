import json
import os
import shutil


def is_valid_history(data):
    """Проверяет, что данные похожи на историю RP+: список записей с date, reason, amount."""
    if not isinstance(data, list):
        return False

    for record in data:
        if not isinstance(record, dict):
            return False
        if not {"date", "reason", "amount"} <= record.keys():
            return False
        if not isinstance(record["date"], str):
            return False
        if not isinstance(record["reason"], str):
            return False
        if not str(record["amount"]).strip().isdigit():
            return False

    return True


class Storage:
    def __init__(self, file_path="history.json"):
        self.file_path = file_path

    def load(self):
        ## Читает все записи из файла. Возвращает список словарей
        if not os.path.exists(self.file_path):
            return []
        try:
            with open(self.file_path, encoding="utf-8") as file:
                return json.load(file)
        except json.JSONDecodeError:
            return []

    def save_all(self, records):
        ## Пишет во временный файл, затем подменяет основной.
        ## Так при сбое не остаётся обрезанный history.json.
        temp_path = f"{self.file_path}.tmp"
        with open(temp_path, "w", encoding="utf-8") as file:
            json.dump(records, file, ensure_ascii=False, indent=2)
            file.flush()
            os.fsync(file.fileno())
        os.replace(temp_path, self.file_path)

    def add(self, date, reason, amount):
        ## Добавляет новую запись и сохраняет в файл
        records = self.load()
        records.append({"date": date, "reason": reason, "amount": amount})
        self.save_all(records)

    def backup(self):
        ## Копия текущего файла рядом с ним. Возвращает путь к копии или None
        if not os.path.exists(self.file_path):
            return None
        backup_path = str(self.file_path).replace(".json", ".backup.json")
        shutil.copy2(self.file_path, backup_path)
        return backup_path

    def total_balance(self):
        ## Считает сумму всех amount
        return sum(int(record["amount"]) for record in self.load())
