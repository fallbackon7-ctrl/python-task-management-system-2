
from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date,
)

tasks = []


def add_task(title, description, due_date):
    if not validate_task_title(title):
        print("Invalid task title.")
        return

    if not validate_task_description(description):
        print("Invalid task description.")
        return

    if not validate_due_date(due_date):
        print("Invalid due date. Use YYYY-MM-DD.")
        return

    tasks.append({
        "title": title.strip(),
        "description": description.strip(),
        "due_date": due_date,
        "completed": False,
    })
    print("Task added successfully!")


def mark_task_as_complete(index, tasks=tasks):
    if not tasks:
        print("No tasks currently.")
        return

    if not isinstance(index, int) or index < 1 or index > len(tasks):
        print("Invalid task number.")
        return

    tasks[index - 1]["completed"] = True
    print("Task marked as complete!")


def view_pending_tasks(tasks=tasks):
    pending = [task for task in tasks if not task["completed"]]

    if not pending:
        print("No pending tasks.")
        return

    for index, task in enumerate(pending, start=1):
        print(f"{index}. {task['title']}")
        print(f"   Description: {task['description']}")
        print(f"   Due Date: {task['due_date']}")


def calculate_progress(tasks=tasks):
    if not tasks:
        return 0

    completed = sum(1 for task in tasks if task["completed"])
    return completed / len(tasks) * 100
