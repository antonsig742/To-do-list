"""
Модуль базовых моделей

Содержит класс Task (одна задача) и TaskNode (узел связного списка).
"""

from datetime import datetime

class Task:
    """
    Представляет одну задачу в системе управления

    Аттрибуты:
        title - Название задачи
        priority - Приоритет задачи (1 — низкий, 10 — высокий)
        duration - Время выполнения в минутах
        deadline - Крайний срок выполнения задачи
    """

    def __init__(self, title, priority, duration, deadline):
        """
        Инициализирует задачу с заданными параметрами.
        """
        if not (1 <= priority <= 10):
            raise ValueError("Приоритет должен быть от 1 до 10.")
        if duration <= 0:
            raise ValueError("Время выполнения должно быть положительным.")

        self.title = title
        self.priority = priority
        self.duration = duration
        self.deadline = deadline

    def __repr__(self):

        """Возвращает строковое представление задачи."""

        formatted = self.deadline.strftime("%Y-%m-%d %H:%M")
        return (
            f"Task(title='{self.title}', priority={self.priority}, "
            f"duration={self.duration} мин, deadline={formatted})"
        )

    def copy(self):
        """
        Создает копию текущей задачи
        Возвращает задачу с теми же полями
        """
        return Task(
            title=self.title,
            priority=self.priority,
            duration=self.duration,
            deadline=self.deadline,
        )


class TaskNode:
    """
    Узел односвязного списка задач.
    """

    def __init__(self, task):
        """
        Инициализирует узел с задачей.
        """
        self.task = task
        self.next_node = None
