![CLI Task Manager banner](assets/banner.svg)

<div align="center">

[![Live Preview](https://img.shields.io/badge/Live_Preview-Open-10b981?style=for-the-badge)](https://komalaslam02.github.io/python-cli-task-manager/index.html)

</div>

# CLI Task Manager

## Project Title and Overview
**Project:** CLI Task Manager (Project Studio)

A command-line application that helps users organize daily tasks by category and status, plus a separate analyzer that reports progress. It uses only the Python standard library. Data is held in memory, so it is cleared when a program closes.

| Item | Detail |
|---|---|
| Language | Python 3 (tested on 3.12.3) |
| Dependencies | None |
| Categories | Study, Work, Personal, Health |
| Statuses | Pending, Completed |

```
python-cli-task-manager/
├── task_manager.py
├── task_summary_analyzer.py
├── README.md
├── index.html   (web app preview)
├── assets/   (banner and chart)
└── tests/    (run_tests.py, web_preview_test.js)
```

## Methodology
1. Broke the requirements into one function per operation.
2. Stored fixed options in tuples, and tasks as a list of dictionaries.
3. Validated every input and repeated the prompt on errors.
4. Tested functions directly (unit cases), then ran each program with scripted keyboard input (test cases).
5. Built a browser version (`index.html`) and tested it in a simulated browser.

## Description of Both Programs

### Program 1: `task_manager.py`
An interactive menu that repeats until **Exit** is chosen.

| Option | Function | What it does |
|---|---|---|
| 1 | `add_task` | Adds a task with a unique ID and `Pending` status; blank fields are rejected |
| 2 | `display_all` | Shows ID, title, description, category and status |
| 3 | `search_task` | Finds by exact ID or part of a title (any letter case) |
| 4 | `update_status` | Sets `Pending` or `Completed` |
| 5 | `delete_task` | Removes by ID and confirms |
| 6 | `display_by_category` | Shows one category |
| 7 | `count_tasks` | Total, pending and completed counts |
| 8 | (in `main`) | Exits |

```mermaid
flowchart TD
    A([Start]) --> B[Show menu]
    B --> C{Choice}
    C -->|1 to 7| D[Run the operation]
    D --> B
    C -->|Invalid| E[Show error]
    E --> B
    C -->|8| F([Goodbye])
```

### Program 2: `task_summary_analyzer.py`
Works on its own: it asks how many tasks to analyze, collects title, category and status, then prints totals, category counts, completion percentage, and pending and completed lists.

**Completion percentage** = completed ÷ total × 100 (reported as 0.00% when there are no tasks).

```mermaid
flowchart TD
    A([Start]) --> B[Ask number of tasks]
    B --> C{Whole number, 0 or more?}
    C -->|No| B
    C -->|Yes| D[Collect and validate each task]
    D --> E[Analyze]
    E --> F[Print summary report]
    F --> G([End])
```

## Python Concepts Used

| Concept | How it is used |
|---|---|
| Variables and data types | Strings, integers, floats, dictionaries |
| `input()` / `print()` | All user interaction |
| `if` / `elif` / `else`, conditional expressions | Validation and decisions (`if` with early `return`; `x if total else 0.0`) |
| `for` and `while` loops | Listing and filtering; menu and re-prompting |
| Functions, parameters, return values | e.g. `choose_option(label, options)`, `analyze_tasks(tasks)` |
| Global and local scope | `tasks`, `next_task_id` are global; `global` is declared where the ID changes |
| String methods | `.strip()`, `.title()`, `.lower()`, `.join()` |
| List operations | `.append()`, `.remove()`, `len()` |
| Tuples | `CATEGORIES`, `STATUSES` |
| Searching and filtering | `search_matches`, list comprehensions |
| Error handling | `try` / `except` for bad numbers and Ctrl+C / Ctrl+D |
| f-strings | Formatted report, e.g. `{percentage:.2f}` |

## How to Run Both Programs
Install Python 3, then:

```bash
git clone https://github.com/komalaslam02/python-cli-task-manager.git
cd python-cli-task-manager

python task_manager.py            # Program 1
python task_summary_analyzer.py   # Program 2
python tests/run_tests.py         # optional: re-run all tests
```
On macOS or Linux use `python3` if `python` is not found. Follow the on-screen prompts.

## Web App Preview
<div align="center">

[![Open the web app](https://img.shields.io/badge/Open_the_Web_App-10b981?style=for-the-badge)](https://komalaslam02.github.io/python-cli-task-manager/index.html)

</div>

`index.html` is a browser version of both programs, so the project can be shown like a real mobile-style web app (three rounded phone cards on a gradient background). It needs no installation and no internet connection once opened.

| Screen | What you can do |
|---|---|
| Task Management card | Add tasks (title, description, category), search by ID or title, filter by category, mark Pending or Completed, delete, see live counts |
| Reports card (Summary Analyzer) | Enter a task count, fill in tasks, and get totals, category bars, completion percentage, and pending and completed lists |
| Progress card | Live completion ring, Total/Pending/Completed counts, and a short About note |

```mermaid
flowchart LR
    A[Browser: index.html] --> B[Task Management card]
    A --> C[Reports card]
    B --> D[Validate input]
    C --> D
    D --> E[Update task list in memory]
    E --> F[Redraw page]
```

**How to open it:** click the Live Preview badge at the top, or download `index.html` and double-click it.

**Important:** the web page follows the same rules and calculations as the Python programs, but the assessed programs are `task_manager.py` and `task_summary_analyzer.py`. Data is kept in memory and cleared when the page is refreshed, just like the command-line versions.

### Web preview test results
**Result: 30/30 passed.** These tests load `index.html` in a simulated browser (jsdom), click the buttons and read the page.

```bash
npm install jsdom
node tests/web_preview_test.js
```

| ID | Scenario | Expected (output contains) | Result |
|---|---|---|---|
| WP01 | Page opens with empty task list | `No tasks available.` | Pass |
| WP02 | Add a valid task | `Task added successfully with ID 1.` | Pass |
| WP02b | Counts after adding (total/pending/completed) | `1/1/0` | Pass |
| WP03 | Empty title is rejected | `title cannot be empty` | Pass |
| WP04 | Empty description is rejected | `description cannot be empty` | Pass |
| WP05 | No category selected is rejected | `valid category` | Pass |
| WP05b | Rejected tasks are not added | `1/1/0` | Pass |
| WP06 | Search by title (any letter case) | `Complete Python project` | Pass |
| WP07 | Search by task ID | `Complete Python project` | Pass |
| WP08 | Search for a missing task | `Task not found.` | Pass |
| WP09 | Update status to Completed | `updated to Completed` | Pass |
| WP09b | Counts after update | `1/0/1` | Pass |
| WP10 | Filter by a category with no tasks | `No tasks found in Health.` | Pass |
| WP10b | Filter by Study shows the task | `Complete Python project` | Pass |
| WP11 | Delete a task | `deleted successfully` | Pass |
| WP11b | List is empty after delete | `No tasks available.` | Pass |
| WP12 | Deleted ID is not reused | `with ID 2.` | Pass |
| WP13 | Analyzer rejects text as count | `whole number` | Pass |
| WP14 | Analyzer rejects negative count | `cannot be negative` | Pass |
| WP15 | Zero tasks | `No tasks to analyze.` | Pass |
| WP15b | Zero tasks percentage | `0.00%` | Pass |
| WP16 | Analyzer rejects empty title | `title cannot be empty` | Pass |
| WP16b | Analyzer rejects missing category | `valid category` | Pass |
| WP16c | Analyzer rejects missing status | `valid status` | Pass |
| WP17 | Mixed statuses give 33.33% | `33.33%` | Pass |
| WP17b | Mixed: completed/pending counts | `1/2` | Pass |
| WP18 | All completed gives 100% | `100.00%` | Pass |
| WP19 | All pending gives 0% | `0.00%` | Pass |
| WP20 | Same category repeated | `3` | Pass |
| WP21 | Sample data button builds the 33.33% report | `33.33%` | Pass |

## Sample Input and Output
Captured from real runs; typed input appears after each prompt.

### Program 1
```text
===== CLI TASK MANAGER =====
1. Add a new task
2. Display all tasks
3. Search for a task
4. Update task status
5. Delete a task
6. Display tasks by category
7. Count tasks
8. Exit
Enter your choice (1-8): 1
Task title: Complete Python project
Task description: Build both programs
Select category (1. Study, 2. Work, 3. Personal, 4. Health): Study
Task added successfully with ID 1.

===== CLI TASK MANAGER =====
1. Add a new task
2. Display all tasks
3. Search for a task
4. Update task status
5. Delete a task
6. Display tasks by category
7. Count tasks
8. Exit
Enter your choice (1-8): 1
Task title: Morning walk
Task description: 30 minutes
Select category (1. Study, 2. Work, 3. Personal, 4. Health): 4
Task added successfully with ID 2.

===== CLI TASK MANAGER =====
1. Add a new task
2. Display all tasks
3. Search for a task
4. Update task status
5. Delete a task
6. Display tasks by category
7. Count tasks
8. Exit
Enter your choice (1-8): 4
Enter task ID to update: 1
Select status (1. Pending, 2. Completed): Completed
Task 1 status updated to Completed.

===== CLI TASK MANAGER =====
1. Add a new task
2. Display all tasks
3. Search for a task
4. Update task status
5. Delete a task
6. Display tasks by category
7. Count tasks
8. Exit
Enter your choice (1-8): 2
----------------------------------------
ID          : 1
Title       : Complete Python project
Description : Build both programs
Category    : Study
Status      : Completed
----------------------------------------
ID          : 2
Title       : Morning walk
Description : 30 minutes
Category    : Health
Status      : Pending
----------------------------------------

===== CLI TASK MANAGER =====
1. Add a new task
2. Display all tasks
3. Search for a task
4. Update task status
5. Delete a task
6. Display tasks by category
7. Count tasks
8. Exit
Enter your choice (1-8): 7
Total tasks     : 2
Pending tasks   : 1
Completed tasks : 1

===== CLI TASK MANAGER =====
1. Add a new task
2. Display all tasks
3. Search for a task
4. Update task status
5. Delete a task
6. Display tasks by category
7. Count tasks
8. Exit
Enter your choice (1-8): 8
Goodbye!
```

### Program 2
```text
How many tasks do you want to analyze? 3

--- Task 1 of 3 ---
Task title: Write report
Category (Study/Work/Personal/Health): Work
Status (Pending/Completed): Completed

--- Task 2 of 3 ---
Task title: Revise loops
Category (Study/Work/Personal/Health): Study
Status (Pending/Completed): Pending

--- Task 3 of 3 ---
Task title: Drink water
Category (Study/Work/Personal/Health): Health
Status (Pending/Completed): Pending

========== SUMMARY REPORT ==========
Total tasks           : 3
Completed tasks       : 1
Pending tasks         : 2
Completion percentage : 33.33%

Tasks per category:
  Study    : 1
  Work     : 1
  Personal : 0
  Health   : 1

Pending tasks:
  1. Revise loops
  2. Drink water

Completed tasks:
  1. Write report
```

## Unit Cases and Test Cases with Test Results
**Result: 35/35 passed** on Python 3.12.3, 20 December 2026.

![Test results chart](assets/test_results.svg)

### Unit cases
| ID | Check | Expected | Actual | Result |
|---|---|---|---|---|
| U01 | find_by_id("1") | 'Read book' | 'Read book' | Pass |
| U02 | find_by_id("5") | None | None | Pass |
| U03 | search_matches("  ") | [] | [] | Pass |
| U04 | len(search_matches("book")) | 1 | 1 | Pass |
| U05 | analyze_tasks([])['percentage'] | 0.0 | 0.0 | Pass |
| U06 | 1 of 2 completed: percentage | 50.0 | 50.0 | Pass |
| U07 | Work category count | 2 | 2 | Pass |
| U08 | pending list | ['B'] | ['B'] | Pass |

### Program 1 test cases
| ID | Type | Scenario | Input (one per line, `/` separated) | Expected | Actual | Result |
|---|---|---|---|---|---|---|
| TM01 | Valid | Add a valid task | `1` / `Read book` / `Chapter 1` / `Study` / `8` | Task saved with ID 1 | Output showed: `added successfully with ID 1` | Pass |
| TM02 | Invalid | Empty title | `1` / (blank) / `A` / `B` / `1` / `8` | Error, then asks again | Output showed: `cannot be empty`; `ID 1` | Pass |
| TM03 | Invalid | Empty description | `1` / `A` / (blank) / `B` / `1` / `8` | Error, then asks again | Output showed: `cannot be empty`; `ID 1` | Pass |
| TM04 | Invalid | Invalid category | `1` / `A` / `B` / `Sports` / `Work` / `8` | Error, then asks again | Output showed: `invalid category`; `ID 1` | Pass |
| TM05 | Boundary | View empty task list | `2` / `8` | Empty-list message | Output showed: `No tasks available.` | Pass |
| TM06 | Valid | Search existing task by ID | `1` / `Read book` / `Chapter 1` / `Study` / `3` / `1` / `8` | Task details shown | Output showed: `Title : Read book` | Pass |
| TM07 | Valid | Search by title, other case | `1` / `Read book` / `Chapter 1` / `Study` / `3` / `READ` / `8` | Task details shown | Output showed: `Title : Read book` | Pass |
| TM08 | Invalid | Search missing task | `1` / `Read book` / `Chapter 1` / `Study` / `3` / `xyz` / `8` | Not-found message | Output showed: `Task not found.` | Pass |
| TM09 | Valid | Update status | `1` / `Read book` / `Chapter 1` / `Study` / `4` / `1` / `Completed` / `7` / `8` | Status becomes Completed | Output showed: `updated to Completed`; `Completed tasks : 1` | Pass |
| TM10 | Invalid | Update unknown ID | `4` / `99` / `8` | Error message | Output showed: `invalid or unavailable task ID` | Pass |
| TM11 | Invalid | Invalid status | `1` / `Read book` / `Chapter 1` / `Study` / `4` / `1` / `Done` / `2` / `8` | Error, then asks again | Output showed: `invalid status`; `updated to Completed` | Pass |
| TM12 | Valid | Delete a task | `1` / `Read book` / `Chapter 1` / `Study` / `5` / `1` / `2` / `8` | Task removed | Output showed: `deleted successfully`; `No tasks available.` | Pass |
| TM13 | Invalid | Delete non-numeric ID | `5` / `abc` / `8` | Error message | Output showed: `invalid or unavailable task ID` | Pass |
| TM14 | Valid | Filter by category | `1` / `Read book` / `Chapter 1` / `Study` / `6` / `Study` / `6` / `Health` / `8` | Only matching tasks | Output showed: `Title : Read book`; `No tasks found in Health.` | Pass |
| TM15 | Boundary | Count with no tasks | `7` / `8` | All counts are 0 | Output showed: `Total tasks : 0` | Pass |
| TM16 | Invalid | Invalid menu option | `9` / `abc` / `8` | Error, menu repeats | Output showed: `Invalid choice`; `Goodbye!` | Pass |
| TM17 | Valid | Exit | `8` | Program ends | Output showed: `Goodbye!` | Pass |

### Program 2 test cases
| ID | Type | Scenario | Input (one per line, `/` separated) | Expected | Actual | Result |
|---|---|---|---|---|---|---|
| SA01 | Valid | Multiple valid tasks | `2` / `A` / `Study` / `Pending` / `B` / `Work` / `Completed` | Report for 2 tasks | Output showed: `Total tasks : 2` | Pass |
| SA02 | Boundary | Zero tasks | `0` | 0 tasks, 0.00% | Output showed: `No tasks to analyze.`; `0.00%` | Pass |
| SA03 | Invalid | Empty title | `1` / (blank) / `A` / `Study` / `Pending` | Error, then asks again | Output showed: `title cannot be empty`; `Total tasks : 1` | Pass |
| SA04 | Invalid | Invalid category | `1` / `A` / `Gym` / `Health` / `Pending` | Error, then asks again | Output showed: `invalid category`; `Health : 1` | Pass |
| SA05 | Invalid | Invalid status | `1` / `A` / `Study` / `Done` / `Completed` | Error, then asks again | Output showed: `invalid status`; `100.00%` | Pass |
| SA06 | Invalid | Count is text or negative | `two` / `-1` / `0` | Both rejected | Output showed: `whole number`; `cannot be negative` | Pass |
| SA07 | Boundary | All completed | `2` / `A` / `Study` / `Completed` / `B` / `Work` / `Completed` | 100.00% | Output showed: `100.00%` | Pass |
| SA08 | Boundary | All pending | `2` / `A` / `Study` / `Pending` / `B` / `Work` / `Pending` | 0.00% | Output showed: `: 0.00%` | Pass |
| SA09 | Valid | Mixed statuses | `3` / `A` / `Study` / `Completed` / `B` / `Work` / `Pending` / `C` / `Health` / `Pending` | 33.33% | Output showed: `33.33%` | Pass |
| SA10 | Valid | Same category repeated | `3` / `A` / `Study` / `Pending` / `B` / `study` / `Pending` / `C` / `STUDY` / `Completed` | Study count is 3 | Output showed: `Study : 3` | Pass |

## Limitations and Future Work
- Tasks are not saved after exit; saving to a JSON file would fix this.
- Titles and descriptions cannot be edited after creation.

## References
- [Python tutorial: control flow and functions](https://docs.python.org/3/tutorial/controlflow.html)
- [Python tutorial: data structures](https://docs.python.org/3/tutorial/datastructures.html)
- [Python tutorial: input and output](https://docs.python.org/3/tutorial/inputoutput.html)
- [Python tutorial: errors and exceptions](https://docs.python.org/3/tutorial/errors.html)
- [PEP 8 style guide](https://peps.python.org/pep-0008/)

## Author Details
- **GitHub Username:** komalaslam02
- **GitHub Repository URL:** https://github.com/komalaslam02/python-cli-task-manager
- **Email Address:** komalaslamdev@gmail.com
