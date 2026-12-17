"""Program 2: Task Summary and Progress Analyzer (works independently of Program 1)."""

CATEGORIES = ("Study", "Work", "Personal", "Health")
STATUSES = ("Pending", "Completed")


def get_task_count():
    """Ask until the user enters a whole number that is 0 or more."""
    while True:
        try:
            count = int(input("How many tasks do you want to analyze? ").strip())
        except ValueError:
            print("Error: please enter a whole number.")
            continue
        if count >= 0:
            return count
        print("Error: the number cannot be negative.")


def get_title():
    while True:
        title = input("Task title: ").strip()
        if title:
            return title
        print("Error: title cannot be empty.")


def get_choice(label, options):
    """Accept only one of the defined names (any letter case)."""
    while True:
        value = input(f"{label} ({'/'.join(options)}): ").strip().title()
        if value in options:
            return value
        print(f"Error: invalid {label.lower()}.")


def collect_tasks(count):
    """Return a list of task dictionaries."""
    tasks = []
    for number in range(1, count + 1):
        print(f"\n--- Task {number} of {count} ---")
        tasks.append({"title": get_title(),
                      "category": get_choice("Category", CATEGORIES),
                      "status": get_choice("Status", STATUSES)})
    return tasks


def analyze_tasks(tasks):
    """Calculate and return the summary as a dictionary."""
    completed = [task["title"] for task in tasks if task["status"] == "Completed"]
    pending = [task["title"] for task in tasks if task["status"] == "Pending"]
    category_counts = {category: 0 for category in CATEGORIES}
    for task in tasks:
        category_counts[task["category"]] += 1
    total = len(tasks)
    percentage = len(completed) / total * 100 if total else 0.0  # avoid dividing by 0
    return {"total": total, "completed": completed, "pending": pending,
            "categories": category_counts, "percentage": percentage}


def print_list(heading, titles):
    print(f"\n{heading}:")
    if not titles:
        print("  None")
    for number, title in enumerate(titles, 1):
        print(f"  {number}. {title}")


def print_report(summary):
    print("\n========== SUMMARY REPORT ==========")
    if summary["total"] == 0:
        print("No tasks to analyze.")
    print(f"Total tasks           : {summary['total']}")
    print(f"Completed tasks       : {len(summary['completed'])}")
    print(f"Pending tasks         : {len(summary['pending'])}")
    print(f"Completion percentage : {summary['percentage']:.2f}%")
    print("\nTasks per category:")
    for category, count in summary["categories"].items():
        print(f"  {category:<9}: {count}")
    print_list("Pending tasks", summary["pending"])
    print_list("Completed tasks", summary["completed"])


def main():
    try:
        print_report(analyze_tasks(collect_tasks(get_task_count())))
    except (KeyboardInterrupt, EOFError):
        print("\nProgram closed.")


if __name__ == "__main__":
    main()
