# === Stage 12: Поиск дубликатов ===
# Project: ToolLibrary
tool_dedup.py

from typing import Iterable, Hashable


def normalize_field(value: Hashable) -> str:
    """Нормализовать значение поля к сопоставимому виду."""
    if value is None:
        return ""
    text = str(value).strip().lower()
    text = " ".join(text.split())
    return text


def normalize_fields(fields: Iterable[Hashable]) -> tuple:
    """Нормализовать набор полей инструмента в кортеж для хеширования."""
    return tuple(normalize_field(field) for field in fields)


def find_duplicates(tools: Iterable) -> list:
    """Найти группы инструментов, являющихся дубликатами.

    Два инструмента считаются дубликатами, если их нормализованные
    значения полей совпадают. Возвращает список групп, где каждая группа
    содержит инструменты (в исходном виде).
    """
    groups: dict = {}
    for tool in tools:
        key = normalize_fields(getattr(tool, "fields", tool))
        groups.setdefault(key, []).append(tool)
    return [group for group in groups.values() if len(group) > 1]


def find_duplicate_keys(tools: Iterable) -> set:
    """Вернуть множество ключей полей, имеющих дубликаты."""
    keys: set = set()
    for tool in tools:
        key = normalize_fields(getattr(tool, "fields", tool))
        if len(key) > 1:
            keys.add(key)
    return keys
