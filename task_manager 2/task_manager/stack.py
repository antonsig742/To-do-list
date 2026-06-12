"""
Модуль стека отмены операций на основе односвязного списка
"""


class StackNode:
    """
    Узел стека для хранения записей об операциях
    """

    def __init__(self, data):
        """
        Инициализирует узел стека.
        """
        self.data = data
        self.next_node = None


class UndoStack:
    """
    Стек для хранения истории операций (добавление,
    удаление, изменение задач)
    Реализован на основе связного списка
    """

    def __init__(self):
        """Инициализирует пустой стек."""
        self.top = None
        self.size: int = 0

    def push(self, record):
        """
        Помещает запись об операции на вершину стека.
        Принимает словарь с описанием операции.
        """
        new_node = StackNode(record)
        new_node.next_node = self.top
        self.top = new_node
        self.size += 1

    def pop(self):
        """
        Извлекает запись с вершины стека.
        Возвращает словарь с описанием последней операции или None, если стек пуст.
        """
        if self.is_empty():
            return None
        record = self.top.data
        self.top = self.top.next_node
        self.size -= 1
        return record

    def peek(self):
        """
        Возвращает запись с вершины стека без удаления.
        """
        if self.is_empty():
            return None
        return self.top.data

    def is_empty(self):
        """Возвращает True, если стек пуст."""
        return self.top is None

    def __len__(self):
        """Возвращает количество записей в стеке."""
        return self.size
