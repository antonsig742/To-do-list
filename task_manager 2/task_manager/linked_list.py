"""
Модуль связного списка задач.
"""

from task_manager.models import Task, TaskNode

class TaskLinkedList:
    """
    Односвязный список для хранения задач.
    Используется как основное хранилище задач.
    """

    def __init__(self):
        """Инициализирует пустой список задач."""
        self.head = None
        self.size: int = 0

    def append(self, task):
        """
        Добавляет задачу в конец списка.
        """
        new_node = TaskNode(task)
        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next_node is not None:
                current = current.next_node
            current.next_node = new_node
        self.size += 1

    def remove(self, title):
        """
        Удаляет задачу по названию и возвращает её
        """
        current = self.head
        previous = None

        while current is not None:
            if current.task.title == title:
                if previous is None:
                    self.head = current.next_node
                else:
                    previous.next_node = current.next_node
                self.size -= 1
                return current.task
            previous = current
            current = current.next_node

        return None

    def find(self, title):
        """
        Ищет задачу по названию (линейный поиск).
        Возвращает искомую задачу или None, если ничего не найдено
        """
        current = self.head
        while current is not None:
            if current.task.title == title:
                return current.task
            current = current.next_node
        return None

    def get_all_tasks(self):
        """
        Возвращает все задачи списка в виде списка
        """
        result = []
        current = self.head
        while current is not None:
            result.append(current.task)
            current = current.next_node
        return result

    def is_empty(self):
        """Возвращает True, если список пуст."""
        return self.head is None

    def __len__(self):
        """Возвращает количество задач в списке."""
        return self.size
