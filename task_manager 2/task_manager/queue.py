"""
Модуль очереди задач на исполнение
Задачи добавляются в хвост и извлекаются с головы — первой пришла, первой выполняется.
"""

from task_manager.models import Task, TaskNode

class TaskQueue:
    """
    Очередь задач на исполнение
    Реализована на основе односвязного списка
    Аттрибуты:
        head - Первый узел очереди (голова)
        tail - Последний узел очереди (хвост)
        size - Количество задач в очереди
    """

    def __init__(self):
        """Инициализирует пустую очередь"""
        self.head = None
        self.tail = None
        self.size = 0

    def enqueue(self, task):
        """
        Добавляет задачу в конец очереди.
        """
        new_node = TaskNode(task)
        if self.tail is None:
            self.head = self.tail = new_node
        else:
            self.tail.next_node = new_node
            self.tail = new_node
        self.size += 1

    def dequeue(self):
        """
        Извлекает задачу из начала очереди.
        Возвращает задачу или None, если очередь пуста
        """
        if self.head is None:
            return None

        task = self.head.task
        self.head = self.head.next_node
        if self.head is None:
            self.tail = None
        self.size -= 1
        return task

    def peek(self):
        """
        Возвращает задачу из начала очереди без удаления
        Возвращает задачу или None, если очередь пуста
        """
        if self.head is None:
            return None
        return self.head.task

    def is_empty(self):
        """Возвращает True, если очередь пуста"""
        return self.head is None

    def __len__(self):
        """Возвращает количество задач в очереди"""
        return self.size

    def display(self):
        """Выводит все задачи в очереди в порядке ожидания"""
        if self.is_empty():
            print("Очередь задач пуста.")
            return

        print(f"\n=== Очередь задач на исполнение ({self.size} шт.) ===")
        print("-" * 55)
        current = self.head
        position = 1
        while current is not None:
            task = current.task
            formatted = task.deadline.strftime("%Y-%m-%d %H:%M")
            print(
                f"{position}. {task.title} | "
                f"приоритет: {task.priority} | "
                f"длительность: {task.duration} мин | "
                f"дедлайн: {formatted}"
            )
            current = current.next_node
            position += 1
        print("-" * 55)
