from autogen_agentchat.agents import AssistantAgent

from app.core.base_agent import BaseAgent

class AutoGenAgent(BaseAgent):

    def __init__(self, assistant):

        self.assistant = assistant

    async def chat(self, context: str):

        result = await self.assistant.run(
            task=context
        )

        return result.messages[-1].content