from app.memory.base_memory import BaseMemory


class ChatMemory(BaseMemory):

    def __init__(self):
        self.messages = []