# === Stage 19: Скользящее среднее ===
# Project: ToolLibrary
from statistics import mean

SLIDING_WINDOW = 3


def sliding_mean(values):
    if not values:
        return None
    result = []
    for i in range(len(values)):
        window = values[max(0, i - SLIDING_WINDOW + 1):i + 1]
        result.append(mean(window))
    return result


def average_zalog_by_category(tools):
    grouped = {}
    for tool in tools:
        grouped.setdefault(tool.category, []).append(tool.zalog)
    averages = {}
    for category, zalog_values in grouped.items():
        averages[category] = sliding_mean(zalog_values)
    return averages


class Tool:

    def __init__(self, name, category, zalog, condition):
        self.name = name
        self.category = category
        self.zalog = zalog
        self.condition = condition


def build_sample_tools():
    return [
        Tool("Отвёртка", "Разборка", 500, "хорошее"),
        Tool("Набор бит", "Разборка", 800, "плохое"),
        Tool("Ключ", "Разборка", 300, "хорошее"),
        Tool("Сверло", "Дрель", 600, "хорошее"),
        Tool("Бит", "Дрель", 400, "среднее"),
    ]


if __name__ == "__main__":
    tools = build_sample_tools()
    averages = average_zalog_by_category(tools)
    for category, value in averages.items():
        print(f"{category}: {value}")
