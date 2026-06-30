from app.memory.base_memory import BaseMemory


class ChatMemory(BaseMemory):

    def __init__(self):
        self.messages = []

    def save(self, role, content):
        self.messages.append({
            "role": role,
            "content": content,
        })

    def load(self):
        return self.messages

    def clear(self):
        self.messages.clear()