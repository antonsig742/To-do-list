"""
Модуль бинарного дерева поиска по дедлайнам.

Поддерживает рекурсивный обход по порядку для вывода задач
в порядке возрастания дедлайна, а также быстрый поиск
задач с самым ранним и самым поздним сроком
"""

from datetime import datetime
from task_manager.models import Task


class Treenode:
    """
    Узел бинарного дерева поиска.
    """

    def __init__(self, task):
        """
        Инициализирует узел с задачей.
        Принимает задачу, дедлайн которой служит ключом.
        """
        self.task = task
        self.left = None
        self.right = None


class Deadline:
    """
    Бинарное дерево поиска, индексирующее задачи по дедлайнам.
    Левое поддерево содержит задачи с дедлайном меньше, чем у узла.
    Правое поддерево содержит задачи с дедлайном больше, чем у узла.
    """

    def __init__(self):
        """Инициализирует пустое дерево."""
        self.root = None
        self.size = 0

    def insert(self, task):
        """
        Вставляет задачу в дерево по дедлайну
        При совпадении дедлайнов новая задача идёт в правое поддерево
        """
        self.root = self._insert_recursive(self.root, task)
        self.size += 1

    def _insert_recursive(self, node, task):
        """
        Рекурсивная вставка задачи в поддерево
        Возвразает новый узел поддерева.
        """
        if node is None:
            return Treenode(task)

        if task.deadline <= node.task.deadline:
            node.left = self._insert_recursive(node.left, task)
        else:
            node.right = self._insert_recursive(node.right, task)

        return node

    def inorder(self) -> list[Task]:
        """
        Рекурсивный симметричный обход дерева.
        Возвращает задачи, отсортированные по возрастанию дедлайна.
        """
        result = []
        self._inorder_recursive(self.root, result)
        return result

    def _inorder_recursive(self, node, result):
        """
        Рекурсивная часть симметричного обхода.
        """
        if node is not None:
            self._inorder_recursive(node.left, result)
            result.append(node.task)
            self._inorder_recursive(node.right, result)

    def find_earliest(self):
        """
        Находит задачу с самым ранним дедлайном (крайний левый узел)
        Возвращает задачу с минимальным дедлайном или None, если дерево пусто.
        """
        if self.root is None:
            return None
        current = self.root
        while current.left is not None:
            current = current.left
        return current.task

    def find_latest(self):
        """
        Находит задачу с самым поздним дедлайном (крайний правый узел)
        Возвращает задачу с максимальным дедлайном или None, если дерево пусто.
        """
        if self.root is None:
            return None
        current = self.root
        while current.right is not None:
            current = current.right
        return current.task

    def build_from_tasks(self, tasks):
        """
        Переделывает список задач в дерево
        """
        self.root = None
        self.size = 0
        for task in tasks:
            self.insert(task)

    def is_empty(self):
        """Возвращает True, если дерево пусто."""
        return self.root is None

    def __len__(self):
        """Возвращает количество узлов в дереве."""
        return self.size

    def display(self):
        """
        Выводит задачи в порядке возрастания дедлайна
        Использует рекурсивный симметричный обход
        """
        sorted_tasks = self.inorder()
        if not sorted_tasks:
            print("Дерево дедлайнов пусто.")
            return

        print(f"\n=== Задачи по дедлайнам (всего: {len(sorted_tasks)}) ===")
        print("-" * 55)
        for i, task in enumerate(sorted_tasks, start=1):
            formatted = task.deadline.strftime("%Y-%m-%d %H:%M")
            marker = ""
            earliest = self.find_earliest()
            latest = self.find_latest()
            if earliest and task.deadline == earliest.deadline:
                marker = " [РАННИЙ]"
            elif latest and task.deadline == latest.deadline:
                marker = " [ПОЗДНИЙ]"
            print(
                f"{i}. {task.title} | "
                f"приоритет: {task.priority} | "
                f"длительность: {task.duration} мин | "
                f"дедлайн: {formatted}{marker}"
            )
        print("-" * 55)
