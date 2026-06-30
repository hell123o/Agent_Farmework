from app.memory.chat_memory import ChatMemory


class MemoryManager:

    def __init__(self):

        self.chat_memory = ChatMemory()

    def save_chat(self, role, content):

        self.chat_memory.save(role, content)

    def load_chat(self):

        return self.chat_memory.load()
    
    def clear_chat(self):

        self.chat_memory.clear()