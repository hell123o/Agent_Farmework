from abc import ABC, abstractmethod


class BaseMemory(ABC):

    @abstractmethod
    def save(self, *args, **kwargs):
        """保存数据"""
        pass

    @abstractmethod
    def load(self, *args, **kwargs):
        """读取数据"""
        pass

    @abstractmethod
    def clear(self):
        """清空数据"""
        pass