import json
import os
import re
from datetime import datetime

TASKS_FILE = "tasks.json"

REQUIRED_KEYS = {"id", "title", "due", "done"}


def load_tasks(path=TASKS_FILE):
    """Load the task list from a JSON file. Return an empty list if the file is missing or damaged."""
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print(f"Warning: {path} is damaged. Starting with an empty list.")
        return []

    if not isinstance(data, list) or not all(
        isinstance(task, dict) and REQUIRED_KEYS <= task.keys() for task in data
    ):
        print(f"Warning: {path} has an unexpected format. Starting with an empty list.")
        return []
    return data


def save_tasks(tasks, path=TASKS_FILE):
    """Save the task list safely: write a temporary file, then replace the real one."""
    temp_path = path + ".tmp"
    with open(temp_path, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2)
    os.replace(temp_path, path)


def next_id(tasks):
    """Return one more than the highest id in the list, or 1 if the list is empty."""
    return max((task["id"] for task in tasks), default=0) + 1


def sort_key(task):
    """Pending tasks come first, then by due date. Tasks with no due date go last."""
    return (task["done"], task["due"] is None, task["due"] or "")


def show_tasks(tasks):
    """Print every task in sorted order, using the format from the test plan."""
    if not tasks:
        print("No tasks yet.")
        return
    for task in sorted(tasks, key=sort_key):
        mark = "x" if task["done"] else " "
        due = f" (due {task['due']})" if task["due"] else ""
        print(f"- [{mark}] {task['id']}: {task['title']}{due}")


def is_valid_date(text):
    """Return True if text is a real date in YYYY-MM-DD format."""
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", text):
        return False
    try:
        datetime.strptime(text, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def add_task(tasks, title, due=None):
    """Add a new task with the next free id and return it."""
    task = {"id": next_id(tasks), "title": title, "due": due, "done": False}
    tasks.append(task)
    return task


def mark_done(tasks, task_id):
    """Mark the task with this id as done. Return False if no task has that id."""
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            return True
    return False


def delete_task(tasks, task_id):
    """Remove the task with this id. Return False if no task has that id."""
    for i, task in enumerate(tasks):
        if task["id"] == task_id:
            del tasks[i]
            return True
    return False


def main():
    """Run the command loop until the user types quit."""
    tasks = load_tasks()
    print("Commands: add <title> [YYYY-MM-DD], list, done <id>, delete <id>, quit")

    while True:
        line = input("> ").strip()
        if not line:
            continue

        parts = line.split(maxsplit=1)
        command = parts[0].lower()
        rest = parts[1] if len(parts) > 1 else ""

        if command == "quit":
            print("Goodbye!")
            break

        elif command == "list":
            show_tasks(tasks)

        elif command == "add":
            words = rest.split()
            due = None
            if words and re.fullmatch(r"\d{4}-\d{2}-\d{2}", words[-1]):
                if not is_valid_date(words[-1]):
                    print("Invalid date. Use a real date in YYYY-MM-DD format.")
                    continue
                due = words.pop()
            title = " ".join(words)
            if not title:
                print("Please give the task a title.")
                continue
            task = add_task(tasks, title, due)
            save_tasks(tasks)
            print(f"Added task {task['id']}: {task['title']}")

        elif command in ("done", "delete"):
            try:
                task_id = int(rest)
            except ValueError:
                print(f"Use a number, for example: {command} 3")
                continue

            if command == "done":
                found = mark_done(tasks, task_id)
                message = f"Task {task_id} marked as done."
            else:
                found = delete_task(tasks, task_id)
                message = f"Task {task_id} deleted."

            if found:
                save_tasks(tasks)
                print(message)
            else:
                print(f"No task with id {task_id}.")

        else:
            print(f"Unknown command: {command}")


if __name__ == "__main__":
    main()