# === Stage 23: Текстовая гистограмма ===
# Project: ToolLibrary
def render_deposit_histogram(tools, block_char="█", empty_char=" ", bar_label="Залог:"):
    categories = []
    for tool in tools:
        category = tool.get("category") or tool.get("категория")
        if category not in categories:
            categories.append(category)
    if not categories:
        return bar_label + "\n" + empty_char * 20
    histogram = {}
    for tool in tools:
        category = tool.get("category") or tool.get("категория")
        deposit = tool.get("deposit") or tool.get("залог")
        try:
            value = float(deposit)
        except (TypeError, ValueError):
            continue
        histogram.setdefault(category, []).append(value)
    max_count = max((len(values) for values in histogram.values()), default=1) or 1
    max_deposit = max((max(values) for values in histogram.values()), default=0.0)
    lines = [bar_label]
    for category in sorted(histogram):
        values = histogram[category]
        count = len(values)
        normalized = count / max_count
        blocks = int(round(normalized * len(block_char)))
        blocks = max(0, min(blocks, len(block_char)))
        bar = block_char * blocks + empty_char * (len(block_char) - blocks)
        deposit_values = ", ".join(str(v) for v in values)
        lines.append(f"{category}: {bar} ({count})[{deposit_values}]")
    lines.append("")
    lines.append(f"Макс. залог: {max_deposit:.2f}, категорий: {len(histogram)}")
    return "\n".join(lines)
