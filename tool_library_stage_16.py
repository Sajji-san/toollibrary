# === Stage 16: История изменений ===
# Project: ToolLibrary
from datetime import datetime


class ToolHistoryEntry:
    def __init__(self, action, details, timestamp=None):
        self.action = action
        self.details = details
        self.timestamp = timestamp or datetime.now().isoformat(timespec="seconds")

    def __repr__(self):
        return (
            f"ToolHistoryEntry(action={self.action!r}, "
            f"details={self.details!r}, timestamp={self.timestamp!r})"
        )


class ToolHistory:
    def __init__(self, tool_id):
        self.tool_id = tool_id
        self.entries = []

    def add(self, action, details):
        entry = ToolHistoryEntry(action, details)
        self.entries.append(entry)

    def append(self, action, details):
        self.add(action, details)

    def __len__(self):
        return len(self.entries)

    def __repr__(self):
        return f"ToolHistory(tool_id={self.tool_id!r}, entries={self.entries!r})"


class ToolHistoryManager:
    def __init__(self):
        self._histories = {}

    def get_history(self, tool_id):
        return self._histories.get(tool_id)

    def create_history(self, tool_id):
        history = ToolHistory(tool_id)
        self._histories[tool_id] = history
        return history

    def record_change(self, tool_id, action, details):
        history = self.get_history(tool_id)
        if history is None:
            history = self.create_history(tool_id)
        history.append(action, details)
        return history

    def __len__(self):
        return len(self._histories)
