# === Stage 13: Слияние записей ===
# Project: ToolLibrary
def merge_tool_records(record_a, record_b, tie_breaker="category"):
    """Объединяет две записи инструмента, выбирая победителя для каждого поля.

    Для каждого поля применяется стратегия по умолчанию, а также можно задать
    специфическую стратегию для конкретного поля. При равенстве значений
    применяется приватный хелпер _decide, который использует заданный критерий
    разрешения конфликтов.
    """
    strategies = {
        "name": "first_non_empty",
        "category": tie_breaker,
        "deposit": "higher",
        "condition": "better",
    }
    merged = {}
    for field in ("name", "category", "deposit", "condition"):
        strategy = strategies.get(field, "first_non_empty")
        merged[field] = _decide(field, record_a.get(field), record_b.get(field), strategy)
    return merged


def _decide(field, value_a, value_b, strategy):
    if strategy == "first_non_empty":
        return value_a if value_a is not None else value_b
    if strategy == "higher":
        return value_a if (value_a is not None and value_b is None or value_a > value_b) else value_b
    if strategy == "lower":
        return value_a if (value_a is not None and value_b is None or value_a < value_b) else value_b
    if strategy == "better":
        return _pick_better(field, value_a, value_b)
    if strategy == "worse":
        return _pick_worse(field, value_a, value_b)
    if strategy == "alphabetical":
        return value_a if (value_a is None or value_a < value_b) else value_b
    return value_a if value_a is not None else value_b


def _pick_better(field, value_a, value_b):
    if value_a is None:
        return value_b
    if value_b is None:
        return value_a
    return value_a if value_a == "new" else value_b


def _pick_worse(field, value_a, value_b):
    if value_a is None:
        return value_b
    if value_b is None:
        return value_a
    return value_a if value_a == "broken" else value_a
