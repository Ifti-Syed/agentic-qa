class Planner:
    """Decides which tool(s) to call based on question intent."""

    @staticmethod
    def choose_tools(query: str):
        q = query.lower()
        if any(word in q for word in ["weather", "temperature", "forecast"]):
            return ["weather"]
        if any(word in q for word in ["rate", "currency", "usd", "inr", "exchange"]):
            return ["currency"]
        return ["web_search"]
