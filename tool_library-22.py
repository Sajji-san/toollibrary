# === Stage 22: Топ записей ===
# Project: ToolLibrary
def top_n_by_field(records, field, n):
    """
    Возвращает список из N записей с максимальным значением по полю field.
    Сортировка устойчивая: при равных значениях порядок исходный.
    """
    if n < 0:
        n = 0
    if n > len(records):
        n = len(records)

    indexed = list(enumerate(records))
    indexed.sort(key=lambda pair: pair[1].get(field, 0), reverse=True)

    result = [record for _, record in indexed[:n]]
    return result


def top_n_by_field_desc(records, field, n):
    """
    Возвращает список из N записей с минимальным значением по полю field.
    Сортировка устойчивая: при равных значениях порядок исходный.
    """
    if n < 0:
        n = 0
    if n > len(records):
        n = len(records)

    indexed = list(enumerate(records))
    indexed.sort(key=lambda pair: pair[1].get(field, 0), reverse=False)

    result = [record for _, record in indexed[:n]]
    return result


def top_n_by_field_limit(records, field, n):
    """
    Возвращает список из N записей с максимальным значением по полю field.
    Сортировка устойчивая: при равных значениях порядок исходный.
    """
    if n < 0:
        n = 0
    if n > len(records):
        n = len(records)

    indexed = list(enumerate(records))
    indexed.sort(key=lambda pair: pair[1].get(field, 0), reverse=True)

    result = [record for _, record in indexed[:n]]
    return result
