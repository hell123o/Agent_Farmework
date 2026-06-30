from app.memory.memory_manager import MemoryManager

self.memory = MemoryManager()

class ConversationManager:

    def __init__(self, agent):

        self.agent = agent

    async def chat(self, message):

        result = await self.agent.run(task=message)

        return result.messages[-1].content