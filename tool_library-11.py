# === Stage 11: Быстрые фильтры ===
# Project: ToolLibrary
import datetime


def _parse_date(value):
    """Парсит строку в объект datetime.date.

    Если строка пустая или не распознаётся, возвращает None.
    """
    if not value:
        return None
    try:
        return datetime.datetime.strptime(value, "%Y-%m-%d").date()
    except (ValueError, TypeError):
        return None


def get_records_due_today(records, due_field="due_date"):
    """Возвращает инструменты, срок возврата которых наступил сегодня."""
    today = datetime.date.today()
    result = []
    for record in records:
        due = _parse_date(record.get(due_field))
        if due and due == today:
            result.append(record)
    return result


def get_records_due_this_week(records, due_field="due_date"):
    """Возвращает инструменты, срок возврата которых наступил на этой неделе.

    Неделя определяется по дням недели с понедельника по воскресенье,
    к которому относится текущая дата.
    """
    today = datetime.date.today()
    week_start = today - datetime.timedelta(days=today.weekday())
    week_end = week_start + datetime.timedelta(days=datetime.timedelta(days=6))
    result = []
    for record in records:
        due = _parse_date(record.get(due_field))
        if due and week_start <= due <= week_end:
            result.append(record)
    return result


def get_records_overdue(records, due_field="due_date"):
    """Возвращает инструменты с просроченным сроком возврата."""
    today = datetime.date.today()
    result = []
    for record in records:
        due = _parse_date(record.get(due_field))
        if due and due < today:
            result.append(record)
    return result
