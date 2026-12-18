# === Stage 18: Недельный отчёт ===
# Project: ToolLibrary
from datetime import datetime


def _format_row(cells):
    return "  ".join(str(cell).ljust(18) for cell in cells)


def _format_value(value):
    return str(value)


def render_weekly_report(tools, checkouts, start_date, end_date):
    lines = []
    lines.append("Недельный отчёт ToolLibrary")
    lines.append(f"Период: {start_date} — {end_date}")
    lines.append("=" * 70)

    lines.append(_format_row(["Инструмент", "Категория", "Статус", "Залог"]))
    lines.append("-" * 70)

    for tool in tools:
        status = "Выдан" if any(c.tool_id == tool.id for c in checkouts) else "На складе"
        lines.append(_format_row([tool.name, tool.category, status, tool.deposit]))

    lines.append("")
    lines.append(_format_row(["Выдача", "Инструмент", "Получатель", "Дата"]))
    lines.append("-" * 70)

    for checkout in checkouts:
        lines.append(
            _format_row(
                [
                    f"#{checkout.checkout_id}",
                    tools[checkout.tool_id].name if checkout.tool_id in tools else "-",
                    checkout.borrower,
                    checkout.date,
                ]
            )
        )

    lines.append("")
    lines.append(f"Всего инструментов: {len(tools)}")
    lines.append(f"Всего выдано: {len(checkouts)}")
    lines.append("=" * 70)

    return "\n".join(lines)


if __name__ == "__main__":
    sample_tools = [
        {"id": "T001", "name": "Отвёртка", "category": "Механика", "deposit": 200, "status": "На складе"},
        {"id": "T002", "name": "Дрель", "category": "Механика", "deposit": 500, "status": "Выдан"},
        {"id": "T003", "name": "Лестница", "category": "Помощь", "deposit": 300, "status": "На складе"},
    ]

    sample_checkouts = [
        {"checkout_id": 1, "tool_id": "T002", "borrower": "Иванов А.", "date": "2024-06-10"},
        {"checkout_id": 2, "tool_id": "T001", "borrower": "Петрова Б.", "date": "2024-06-12"},
    ]

    report = render_weekly_report(sample_tools, sample_checkouts, "2024-06-09", "2024-06-15")
    print(report)
