# === Stage 15: Смена статуса ===
# Project: ToolLibrary
status_transitions = {
    "issued": {"borrowed", "returned", "repairs"},
    "borrowed": {"returned", "repairs"},
    "repairs": {"returned"},
    "returned": set(),
}

reason = {
    "borrowed": "Выдано",
    "returned": "Возвращено",
    "repairs": "На ремонт",
}


def set_status(tool, new_status, cause):
    if new_status not in status_transitions:
        raise ValueError(f"Неизвестный статус: {new_status}")
    if tool["status"] not in status_transitions.get(new_status, set()):
        raise ValueError(f"Недопустимый переход из статуса {tool['status']} в {new_status}")
    tool["status"] = new_status
    tool["cause"] = cause
    return tool
