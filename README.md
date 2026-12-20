# Taskly – CLI Task Manager & Summary Analyzer

A Python command-line task management project with a modern, responsive desktop-style web dashboard. The project contains two independent Python programs and a browser-based interface that mirrors their main task-management and reporting features.

## Project Overview

**Project:** CLI Task Manager (Project Studio)  
**Dashboard name:** Taskly  
**Language:** Python 3  
**Web technologies:** HTML, CSS and JavaScript  
**Python dependencies:** None (Python standard library only)

The project helps users organize tasks by category and status. The Task Manager supports creating, viewing, searching, updating and deleting tasks. The separate Summary Analyzer collects its own task data and generates a progress report.

The web interface presents these features in a responsive dashboard inspired by modern task-management applications.

## Dashboard Preview

Open `index.html` in a browser to use the Taskly dashboard.

The dashboard includes:

- A left sidebar for Dashboard, Task Management, Reports & Analyzer, Progress and Settings navigation.
- A top bar with task search and a profile area.
- Summary cards for total, completed, pending and overdue-style task statistics. The counts are based on the Task Manager data; there is no due-date or overdue feature in the underlying Python program.
- A task table with category and status filters.
- A progress section showing the completion percentage and task counts.
- Category breakdown bars and a category distribution chart.
- A recently added tasks panel and a task overview chart.
- A separate Summary Analyzer section for generating reports.

The layout adapts to desktop, tablet and mobile screen sizes.

## Project Modules

### Program 1: Task Manager – `task_manager.py`

This interactive command-line program keeps running until the user selects Exit.

| Option | Function | Description |
|---|---|---|
| 1 | `add_task` | Adds a task with a unique ID, title, description, category and `Pending` status. |
| 2 | `display_all` | Displays all saved tasks and their details. |
| 3 | `search_task` | Searches by exact task ID or part of a title, without case sensitivity. |
| 4 | `update_status` | Changes a task status to `Pending` or `Completed`. |
| 5 | `delete_task` | Deletes a task using its ID. |
| 6 | `display_by_category` | Displays tasks belonging to a selected category. |
| 7 | `count_tasks` | Displays total, pending and completed task counts. |
| 8 | `main` | Exits the program. |

**Task categories:** `Study`, `Work`, `Personal`, `Health`  
**Task statuses:** `Pending`, `Completed`

Task titles and descriptions cannot be empty. Task IDs are unique and deleted IDs are not reused during the program session.

### Program 2: Task Summary Analyzer – `task_summary_analyzer.py`

This program works independently of the Task Manager. It asks how many tasks the user wants to analyze, collects each task's title, category and status, and generates a summary report.

The report includes:

- Total number of tasks.
- Number of completed tasks.
- Number of pending tasks.
- Completion percentage.
- Task counts for each category.
- Separate lists of pending and completed task titles.

**Completion percentage:**

`(Completed tasks / Total tasks) × 100`

If the total number of tasks is zero, the completion percentage is `0.00%`.

## Web Dashboard – `index.html`

The browser interface is named **Taskly**. It provides a visual way to use the main features of both programs.

### 1. Dashboard

The main dashboard displays task statistics, progress, category insights, recently added tasks and a task overview. The statistics and charts update when tasks are added, completed or deleted.

### 2. Task Management

Users can:

- Add a task using its title, description and category.
- Search by task ID or title.
- Filter tasks by category or status.
- Mark a pending task as completed.
- Reopen a completed task by changing it back to pending.
- Delete a task after confirmation.
- View live total, pending and completed counts.

The browser interface uses the same four categories and two statuses as the Python Task Manager.

### 3. Reports & Analyzer

The analyzer is a separate module within the dashboard. Users enter a task count, create the required forms, enter each task's title, category and status, and generate a report. A sample-data button is also available to demonstrate the report.

For this web preview, the analyzer accepts up to 30 tasks at a time. This is a preview limit; the Python program does not impose that same 30-task limit.

### 4. Progress and Category Insights

The dashboard displays the Task Manager's completion percentage, pending and completed counts, category totals, a category distribution chart and recently added tasks.

### Important Data Note

The Task Manager and Summary Analyzer maintain **separate task lists**, just as the two original Python programs work independently. The dashboard currently runs its own JavaScript implementation in the browser; it does not call the Python files or use a backend API.

Data is stored in page memory and is cleared when the browser page is refreshed. The Python programs also keep their data in memory and do not save tasks after they close.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Command-line programs and task/report logic |
| HTML5 | Dashboard page structure |
| CSS3 | Dashboard styling, cards, charts and responsive layout |
| JavaScript | Browser-side task actions, filtering, statistics and report generation |
| Python standard library | Input handling and program logic; no third-party Python packages required |

## Project Structure

```text
python-cli-task-manager/
├── task_manager.py
├── task_summary_analyzer.py
├── README.md
├── index.html
├── assets/
│   ├── banner.svg
│   └── chart/test-results graphic (if included in the repository)
└── tests/
    └── run_tests.py
```

The exact contents of the `assets/` and `tests/` folders depend on the files included in the repository.

## How to Run the Project

### Run the Python Task Manager

1. Install Python 3.
2. Open a terminal in the project folder.
3. Run:

```bash
python task_manager.py
```

### Run the Python Summary Analyzer

```bash
python task_summary_analyzer.py
```

On macOS or Linux, use `python3` if the `python` command is not available.

### Open the Taskly Web Dashboard

1. Open the project folder.
2. Double-click `index.html`, or open it in a browser such as Google Chrome.
3. Alternatively, use the VS Code Live Server extension.
4. Use **New Task** to add a task and explore the dashboard sections.

The dashboard is a static browser application and does not require a Python server or database.

## Testing

The Python programs can be tested using the project's test script, if it is present:

```bash
python tests/run_tests.py
```

The project documentation previously recorded 35 passing Python unit and program test cases on Python 3.12.3. Run the test script again after making code changes to verify the current result.

## Limitations and Future Improvements

- Task data is not saved after a Python program closes or the dashboard page is refreshed.
- The web dashboard is not yet connected to a Python backend.
- The Summary Analyzer is independent and does not automatically import tasks from the Task Manager.
- Task titles and descriptions cannot be edited after creation.
- The web preview limits one analyzer report to 30 tasks.

Possible future improvements include:

- Connect the dashboard to the Python modules through a Flask backend or API.
- Add persistent storage using JSON or a database.
- Allow users to edit task titles and descriptions.
- Add due dates, reminders and real overdue-task tracking.
- Add user authentication and individual task lists.

## Author and Repository

- **GitHub username:** `komalaslam02`
- **GitHub repository:** https://github.com/komalaslam02/python-cli-task-manager
- **Live preview:** https://komalaslam02.github.io/python-cli-task-manager/index.html
- **Email:** komalaslamdev@gmail.com

## References

- [Python Tutorial – Control Flow Tools](https://docs.python.org/3/tutorial/controlflow.html)
- [Python Tutorial – Data Structures](https://docs.python.org/3/tutorial/datastructures.html)
- [Python Tutorial – Input and Output](https://docs.python.org/3/tutorial/inputoutput.html)
- [Python Tutorial – Errors and Exceptions](https://docs.python.org/3/tutorial/errors.html)
- [PEP 8 – Style Guide for Python Code](https://peps.python.org/pep-0008/)
