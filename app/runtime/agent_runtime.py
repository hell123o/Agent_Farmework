from app.memory.memory_manager import MemoryManager

class ConversationManager:

    def __init__(self, agent):

        self.agent = agent

        self.memory = MemoryManager()

    async def chat(self, message):
        self.memory.save_chat("user", message)

        result = await self.agent.run(task=message)
        reply = result.messages[-1].content

        self.memory.save_chat("assistant", reply)
        return reply