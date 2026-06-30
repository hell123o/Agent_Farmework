class ToolRegistry:

    _tools = {}

    @classmethod
    def register(cls, tool):

        cls._tools[tool.__name__] = tool

    @classmethod
    def all(cls):

        return list(cls._tools.values())

    @classmethod
    def names(cls):

        return list(cls._tools.keys())