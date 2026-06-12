from datetime import datetime
from task_manager.manager import TaskManager
from task_manager.models import Task

def parse_deadline(date_string):
    """
    Преобразует строку в объект datetime.
    Принимает строку в формате 'YYYY-MM-DD HH:MM'
    Возвращает объект datetime
    """
    return datetime.strptime(date_string, "%Y-%m-%d %H:%M")


def print_menu() -> None:
    """Выводит главное меню программы"""
    print("\n========== Система управления задачами ==========")
    print("  --- Основные операции ---")
    print("  1. Добавить задачу")
    print("  2. Удалить задачу")
    print("  3. Изменить задачу")
    print("  4. Показать все задачи")
    print("  5. Отменить последнее действие")
    print()
    print("  --- Очередь на исполнение ---")
    print("  6. Добавить задачу в очередь")
    print("  7. Взять следующую задачу из очереди")
    print("  8. Показать очередь задач")
    print()
    print("  --- Дерево дедлайнов ---")
    print("  9. Показать задачи по дедлайнам (in-order)")
    print("  10. Найти самый ранний дедлайн")
    print("  11. Найти самый поздний дедлайн")
    print()
    print("  0. Выйти")
    print("=" * 50)


def input_task_data() -> Task | None:
    """
    Запрашивает у пользователя данные задачи и создаёт ее
    Возвращает задачу или None при ошибке/отсутствии ввода
    """
    title = input("Название задачи: ").strip()
    if not title:
        print("Название не может быть пустым.")
        return None
    try:
        priority = int(input("Приоритет (1-10): "))
        duration = int(input("Время выполнения (мин): "))
        raw_deadline = input("Дедлайн (YYYY-MM-DD HH:MM): ").strip()
        deadline = parse_deadline(raw_deadline)
        return Task(title, priority, duration, deadline)
    except ValueError as error:
        print(f"Ошибка ввода: {error}")
        return None


def run() -> None:
    """
    Запускает работу с менеджером задач
    """
    manager = TaskManager()

    while True:
        print_menu()
        choice = input("Выберите действие: ").strip()

        # ── Основные операции ──
        if choice == "1":
            task = input_task_data()
            if task:
                try:
                    manager.add_task(task)
                except ValueError as error:
                    print(f"Ошибка: {error}")

        elif choice == "2":
            title = input("Название задачи для удаления: ").strip()
            try:
                manager.remove_task(title)
            except ValueError as error:
                print(f"Ошибка: {error}")

        elif choice == "3":
            title = input("Название задачи для изменения: ").strip()
            print("Оставьте поле пустым, чтобы не изменять его.")
            try:
                new_title_input = input("Новое название: ").strip()
                new_title = new_title_input if new_title_input else None

                new_priority_input = input("Новый приоритет (1-10): ").strip()
                new_priority = (
                    int(new_priority_input) if new_priority_input else None
                )

                new_duration_input = input(
                    "Новое время выполнения (мин): "
                ).strip()
                new_duration = (
                    int(new_duration_input) if new_duration_input else None
                )

                new_deadline_input = input(
                    "Новый дедлайн (YYYY-MM-DD HH:MM): "
                ).strip()
                new_deadline = (
                    parse_deadline(new_deadline_input)
                    if new_deadline_input
                    else None
                )

                manager.edit_task(
                    title,
                    new_priority=new_priority,
                    new_duration=new_duration,
                    new_deadline=new_deadline,
                    new_title=new_title,
                )
            except ValueError as error:
                print(f"Ошибка: {error}")

        elif choice == "4":
            manager.display_tasks()

        elif choice == "5":
            manager.undo()

        # ── Очередь на исполнение ──
        elif choice == "6":
            title = input("Название задачи для добавления в очередь: ").strip()
            try:
                manager.enqueue_task(title)
            except ValueError as error:
                print(f"Ошибка: {error}")

        elif choice == "7":
            manager.take_next_task()

        elif choice == "8":
            manager.view_queue()

        # ── Дерево дедлайнов ──
        elif choice == "9":
            manager.show_tasks_by_deadline()

        elif choice == "10":
            manager.find_earliest_deadline()

        elif choice == "11":
            manager.find_latest_deadline()

        elif choice == "0":
            print("Выход из программы.")
            break

        else:
            print("Неизвестная команда. Попробуйте снова.")


if __name__ == "__main__":
    run()
