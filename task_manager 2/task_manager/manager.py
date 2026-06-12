"""
Модуль менеджера задач

Объединяет все структуры данных:
- связный список для хранения всех задач
- стек для отмены операций
- очередь задач на исполнение
- бинарное дерево поиска по дедлайнам
"""

from datetime import datetime
from task_manager.models import Task
from task_manager.linked_list import TaskLinkedList
from task_manager.stack import UndoStack
from task_manager.queue import TaskQueue
from task_manager.tree import DeadlineBST


class TaskManager:
    """
    Управляет списком задач, историей операций,
    очередью на исполнение и деревом дедлайнов

    Аттрибуты:
        tasks - Связный список всех задач
        undo_stack - Стек истории операций
        execution_queue - Очередь задач на исполнение
        deadline_tree - Бинарное дерево по дедлайнам
    """

    def __init__(self):
        """Инициализирует менеджер"""
        self.tasks = TaskLinkedList()
        self.undo_stack = UndoStack()
        self.execution_queue = TaskQueue()
        self.deadline_tree = DeadlineBST()

    def add_task(self, task):
        """
        Добавляет задачу в список, дерево дедлайнов, сохраняет операцию
        """
        if self.tasks.find(task.title) is not None:
            raise ValueError(
                f"Задача с названием '{task.title}' уже существует."
            )

        self.tasks.append(task)
        self.deadline_tree.insert(task)

        self.undo_stack.push({
            "action": "add",
            "task_before": None,
            "task_after": task.copy(),
        })
        print(f"Задача '{task.title}' добавлена.")

    def remove_task(self, title):
        """
        Удаляет задачу по названию из списка и перестраивает дерево.
        """
        removed = self.tasks.remove(title)
        if removed is None:
            raise ValueError(f"Задача '{title}' не найдена.")

        # Перестраиваем дерево дедлайнов, так как нет ссылки на узел
        self.deadline_tree.build_from_tasks(self.tasks.get_all_tasks())

        self.undo_stack.push({
            "action": "remove",
            "task_before": removed.copy(),
            "task_after": None,
        })
        print(f"Задача '{title}' удалена.")

    def edit_task(
        self,
        title,
        new_priority = None,
        new_duration = None,
        new_deadline = None,
        new_title= None,
                ):
        """
        Изменяет параметры задачи и синхронизирует дерево дедлайнов
        Проверяет данные на ошибки и обрабатывает их
        """
        task = self.tasks.find(title)
        if task is None:
            raise ValueError(f"Задача '{title}' не найдена.")

        state_before = task.copy()

        if new_title is not None and new_title != title:
            if self.tasks.find(new_title) is not None:
                raise ValueError(
                    f"Задача с названием '{new_title}' уже существует."
                )
            task.title = new_title

        if new_priority is not None:
            if not (1 <= new_priority <= 10):
                raise ValueError("Приоритет должен быть от 1 до 10.")
            task.priority = new_priority

        if new_duration is not None:
            if new_duration <= 0:
                raise ValueError(
                    "Время выполнения должно быть положительным."
                )
            task.duration = new_duration

        if new_deadline is not None:
            task.deadline = new_deadline

        # Перестраиваем дерево, если дедлайн мог измениться
        if new_deadline is not None:
            self.deadline_tree.build_from_tasks(self.tasks.get_all_tasks())

        self.undo_stack.push({
            "action": "edit",
            "task_before": state_before,
            "task_after": task.copy(),
        })
        print(f"Задача '{state_before.title}' изменена.")

    def undo(self):
        """
        Отменяет последнее действие
        Восстанавливает состояние списка и дерева дедлайнов
        """
        record = self.undo_stack.pop()
        if record is None:
            print("Нет действий для отмены.")
            return

        action = record["action"]

        if action == "add":
            title = record["task_after"].title
            self.tasks.remove(title)
            self.deadline_tree.build_from_tasks(self.tasks.get_all_tasks())
            print(f"Отменено добавление задачи '{title}'.")

        elif action == "remove":
            restored = record["task_before"]
            self.tasks.append(restored)
            self.deadline_tree.build_from_tasks(self.tasks.get_all_tasks())
            print(f"Отменено удаление задачи '{restored.title}'.")

        elif action == "edit":
            state_before = record["task_before"]
            state_after = record["task_after"]

            task = self.tasks.find(state_after.title)
            if task is None:
                print("Ошибка отмены: задача не найдена.")
                return

            task.title = state_before.title
            task.priority = state_before.priority
            task.duration = state_before.duration
            task.deadline = state_before.deadline

            self.deadline_tree.build_from_tasks(self.tasks.get_all_tasks())
            print(
                f"Отменено изменение задачи '{state_after.title}'. "
                f"Восстановлено состояние '{state_before.title}'."
            )


    def enqueue_task(self, title):
        """
        Добавляет существующую задачу в очередь на исполнение.
        """
        task = self.tasks.find(title)
        if task is None:
            raise ValueError(f"Задача '{title}' не найдена.")
        self.execution_queue.enqueue(task)
        print(f"Задача '{title}' добавлена в очередь на исполнение.")

    def take_next_task(self):
        """
        Извлекает следующую задачу из очереди на исполнение
        """
        task = self.execution_queue.dequeue()
        if task is None:
            print("Очередь задач пуста.")
        else:
            print(f"Взята задача из очереди: '{task.title}'.")
        return task

    def view_queue(self):
        """Показывает все задачи в очереди на исполнение."""
        self.execution_queue.display()


    def show_tasks_by_deadline(self):
        """
        Выводит все задачи, отсортированные по дедлайну (возрастание).
        """
        self.deadline_tree.display()

    def find_earliest_deadline(self):
        """
        Находит задачу с самым ранним дедлайном.
        """
        task = self.deadline_tree.find_earliest()
        if task:
            formatted = task.deadline.strftime("%Y-%m-%d %H:%M")
            print(f"Самый ранний дедлайн: '{task.title}' → {formatted}")
        else:
            print("Нет задач.")
        return task

    def find_latest_deadline(self):
        """
        Находит задачу с самым поздним дедлайном.
        """
        task = self.deadline_tree.find_latest()
        if task:
            formatted = task.deadline.strftime("%Y-%m-%d %H:%M")
            print(f"Самый поздний дедлайн: '{task.title}' → {formatted}")
        else:
            print("Нет задач.")
        return task



    def display_tasks(self):
        """Выводит все задачи в текущем порядке хранения."""
        all_tasks = self.tasks.get_all_tasks()
        if not all_tasks:
            print("Список задач пуст.")
            return

        print(f"\nВсего задач: {len(all_tasks)}")
        print("-" * 55)
        for i, task in enumerate(all_tasks, start=1):
            formatted = task.deadline.strftime("%Y-%m-%d %H:%M")
            print(
                f"{i}. {task.title} | "
                f"приоритет: {task.priority} | "
                f"длительность: {task.duration} мин | "
                f"дедлайн: {formatted}"
            )
        print("-" * 55)
