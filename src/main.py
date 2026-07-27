import json
from pathlib import Path


VALID_STATUSES = {"todo", "in_progress", "done"}


def load_tasks(file_path):
    with Path(file_path).open("r", encoding="utf-8") as file:
        tasks = json.load(file)

    for task in tasks:
        if task["status"] not in VALID_STATUSES:
            raise ValueError(f"Invalid task status: {task['status']}")

    return tasks


def status_counts(tasks):
    counts = {status: 0 for status in VALID_STATUSES}

    for task in tasks:
        counts[task["status"]] += 1

    return counts


def completion_percentage(tasks):
    if not tasks:
        return 0.0

    completed = sum(task["status"] == "done" for task in tasks)
    return completed / len(tasks) * 100


def tasks_by_priority(tasks, priority):
    return [task for task in tasks if task["priority"] == priority]


def main():
    tasks = load_tasks("data/tasks.json")
    counts = status_counts(tasks)

    print("TASK PROGRESS REPORT")
    print("-" * 30)
    print(f"Total tasks: {len(tasks)}")
    print(f"Status counts: {counts}")
    print(f"Completion: {completion_percentage(tasks):.1f}%")

    print("High-priority tasks:")
    for task in tasks_by_priority(tasks, "high"):
        print(f"- {task['title']} [{task['status']}]")


if __name__ == "__main__":
    main()
