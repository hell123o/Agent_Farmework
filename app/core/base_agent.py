from abc import ABC, abstractmethod


class BaseAgent(ABC):

    @abstractmethod
    async def chat(self, context: str) -> str:
        """
        与 Agent 对话
        """
        pass