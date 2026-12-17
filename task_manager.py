"""Program 1: CLI Task Manager - add, view, search, update, delete and count tasks."""

CATEGORIES = ("Study", "Work", "Personal", "Health")  # fixed options (tuples)
STATUSES = ("Pending", "Completed")

tasks = []        # global list; each task is a dictionary
next_task_id = 1  # global counter, so deleted IDs are never reused


def get_non_empty(prompt):
    """Ask until the user types something other than blank space."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Error: this field cannot be empty.")


def choose_option(label, options):
    """Let the user pick from a tuple by number or name."""
    menu = ", ".join(f"{number}. {name}" for number, name in enumerate(options, 1))
    while True:
        choice = input(f"Select {label} ({menu}): ").strip().title()
        if choice in options:
            return choice
        for number, name in enumerate(options, 1):
            if choice == str(number):
                return name
        print(f"Error: invalid {label}. Please try again.")


def find_by_id(task_id):
    """Return the task with this ID (given as text), or None."""
    for task in tasks:
        if str(task["id"]) == task_id:
            return task
    return None


def search_matches(keyword):
    """Return tasks whose ID equals, or title contains, the keyword."""
    keyword = keyword.strip().lower()
    if not keyword:
        return []
    return [task for task in tasks
            if str(task["id"]) == keyword or keyword in task["title"].lower()]


def show_tasks(task_list):
    """Print the full details of every task in task_list."""
    for task in task_list:
        print("-" * 40)
        print(f"ID          : {task['id']}")
        print(f"Title       : {task['title']}")
        print(f"Description : {task['description']}")
        print(f"Category    : {task['category']}")
        print(f"Status      : {task['status']}")
    print("-" * 40)


def add_task():
    global next_task_id
    title = get_non_empty("Task title: ")
    description = get_non_empty("Task description: ")
    category = choose_option("category", CATEGORIES)
    tasks.append({"id": next_task_id, "title": title, "description": description,
                  "category": category, "status": STATUSES[0]})
    print(f"Task added successfully with ID {next_task_id}.")
    next_task_id += 1


def display_all():
    if not tasks:
        print("No tasks available.")
        return
    show_tasks(tasks)


def search_task():
    matches = search_matches(input("Enter task ID or title: "))
    if matches:
        show_tasks(matches)
    else:
        print("Task not found.")


def update_status():
    task = find_by_id(input("Enter task ID to update: ").strip())
    if task is None:
        print("Error: invalid or unavailable task ID.")
        return
    task["status"] = choose_option("status", STATUSES)
    print(f"Task {task['id']} status updated to {task['status']}.")


def delete_task():
    task = find_by_id(input("Enter task ID to delete: ").strip())
    if task is None:
        print("Error: invalid or unavailable task ID.")
        return
    tasks.remove(task)
    print(f"Task {task['id']} '{task['title']}' deleted successfully.")


def display_by_category():
    category = choose_option("category", CATEGORIES)
    matches = [task for task in tasks if task["category"] == category]
    if matches:
        show_tasks(matches)
    else:
        print(f"No tasks found in {category}.")


def count_tasks():
    completed = len([task for task in tasks if task["status"] == "Completed"])
    print(f"Total tasks     : {len(tasks)}")
    print(f"Pending tasks   : {len(tasks) - completed}")
    print(f"Completed tasks : {completed}")


def show_menu():
    print("\n===== CLI TASK MANAGER =====")
    print("1. Add a new task\n2. Display all tasks\n3. Search for a task")
    print("4. Update task status\n5. Delete a task\n6. Display tasks by category")
    print("7. Count tasks\n8. Exit")


def main():
    actions = {"1": add_task, "2": display_all, "3": search_task, "4": update_status,
               "5": delete_task, "6": display_by_category, "7": count_tasks}
    try:
        while True:
            show_menu()
            choice = input("Enter your choice (1-8): ").strip()
            if choice == "8":
                print("Goodbye!")
                break
            if choice in actions:
                actions[choice]()
            else:
                print("Invalid choice. Please enter a number from 1 to 8.")
    except (KeyboardInterrupt, EOFError):  # Ctrl+C / Ctrl+D
        print("\nProgram closed.")


if __name__ == "__main__":
    main()
