"""
Simple To-Do List App
A beginner-friendly command-line to-do list using only basic Python
(lists, dictionaries, loops, and functions). Tasks are saved to a
text file so they aren't lost when you close the program.
"""

FILENAME = "tasks.txt"


def load_tasks():
    """Read tasks from the file into a list."""
    tasks = []
    try:
        with open(FILENAME, "r") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                status, title = line.split("|", 1)
                tasks.append({"title": title, "done": status == "1"})
    except FileNotFoundError:
        pass
    return tasks


def save_tasks(tasks):
    """Write all tasks back to the file."""
    with open(FILENAME, "w") as f:
        for task in tasks:
            status = "1" if task["done"] else "0"
            f.write(f"{status}|{task['title']}\n")


def show_tasks(tasks):
    if not tasks:
        print("\nNo tasks yet!\n")
        return
    print("\nYour Tasks:")
    for i, task in enumerate(tasks, start=1):
        status = "✔" if task["done"] else " "
        print(f"{i}. [{status}] {task['title']}")
    print()


def add_task(tasks):
    title = input("Enter new task: ").strip()
    if title:
        tasks.append({"title": title, "done": False})
        print("Task added!\n")
    else:
        print("Task cannot be empty.\n")


def complete_task(tasks):
    show_tasks(tasks)
    if not tasks:
        return
    try:
        num = int(input("Enter task number to mark as done: "))
        tasks[num - 1]["done"] = True
        print("Task marked as done!\n")
    except (ValueError, IndexError):
        print("Invalid task number.\n")


def delete_task(tasks):
    show_tasks(tasks)
    if not tasks:
        return
    try:
        num = int(input("Enter task number to delete: "))
        removed = tasks.pop(num - 1)
        print(f"Deleted: {removed['title']}\n")
    except (ValueError, IndexError):
        print("Invalid task number.\n")


def main():
    tasks = load_tasks()

    while True:
        print("===== TO-DO LIST =====")
        print("1. View tasks")
        print("2. Add task")
        print("3. Mark task as done")
        print("4. Delete task")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            save_tasks(tasks)
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.\n")


if __name__ == "__main__":
    main()
