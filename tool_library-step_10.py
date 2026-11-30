# === Stage 10: Группировка ===
# Project: ToolLibrary
def group_by_category(tools):
    """Группирует инструменты по категории и подсчитывает их количество."""
    groups = {}
    for tool in tools:
        category = tool.get("category")
        groups.setdefault(category, []).append(tool)
    return groups


def count_by_category(tools):
    """Возвращает словарь {категория: количество инструментов}."""
    counts = {}
    for tool in tools:
        category = tool.get("category")
        counts[category] = counts.get(category, 0) + 1
    return counts


def summarize(tools):
    """Формирует сводку: список групп с количеством и суммарным залогом."""
    groups = group_by_category(tools)
    summary = []
    for category, items in groups.items():
        total_deposit = sum(item.get("deposit", 0) for item in items)
        summary.append({
            "category": category,
            "count": len(items),
            "total_deposit": total_deposit,
        })
    return summary


def display_summary(tools):
    """Выводит сводку по категориям в читаемом виде."""
    summary = summarize(tools)
    if not summary:
        print("В библиотеке нет инструментов.")
        return
    for entry in summary:
        bar = "#" * entry["count"]
        print(f"{entry['category']}: {entry['count']} шт. "
              f"(залог {entry['total_deposit']}) {bar}")


def find_category(tools, category):
    """Возвращает инструменты из указанной категории."""
    return [tool for tool in tools if tool.get("category") == category]


def top_categories(tools, limit=3):
    """Возвращает категории с наибольшим количеством инструментов."""
    counts = count_by_category(tools)
    return dict(sorted(counts.items(), key=lambda kv: kv[1], reverse=True)[:limit])
