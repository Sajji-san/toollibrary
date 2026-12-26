# === Stage 21: Серии по дням ===
# Project: ToolLibrary
from collections import Counter


def group_consecutive_days(operations):
    day_groups = Counter()
    current_streak = None
    for operation in operations:
        day = operation["day"]
        if current_streak is not None and day == current_streak + 1:
            current_streak = day
        else:
            current_streak = day
            day_groups[(current_streak, current_streak)] += 1
            for op in operations:
                if op["day"] == day:
                    day_groups[(current_streak, current_streak)][op["tool"]] += 1
    return day_groups


def longest_activity_streak(operations):
    if not operations:
        return []
    day_groups = group_consecutive_days(operations)
    best = max(day_groups.values(), key=lambda group: len(group))
    return best
