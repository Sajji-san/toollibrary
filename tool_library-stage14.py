# === Stage 14: Избранное ===
# Project: ToolLibrary
class ToolLibrary:
    def __init__(self):
        self.tools = {}

    def add_tool(self, name, category, deposit, condition):
        self.tools[name] = {
            "name": name,
            "category": category,
            "deposit": deposit,
            "condition": condition,
            "favorite": False
        }

    def get_favorite_tools(self):
        favorites = [tool for tool in self.tools.values() if tool["favorite"]]
        return favorites

    def toggle_favorite(self, name):
        if name in self.tools:
            self.tools[name]["favorite"] = not self.tools[name]["favorite"]
            return self.tools[name]["favorite"]
        return False
