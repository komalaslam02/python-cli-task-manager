"""Run unit cases and end-to-end test cases:  python tests/run_tests.py"""
import json, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.dont_write_bytecode = True
import task_manager as tm
import task_summary_analyzer as sa


def run(program, lines):
    return subprocess.run([sys.executable, str(ROOT / program)], input="\n".join(lines) + "\n",
                          capture_output=True, text=True, timeout=10)


ADD = ["1", "Read book", "Chapter 1", "Study"]
T1, T2 = "task_manager.py", "task_summary_analyzer.py"
# (id, program, type, scenario, input lines, text that must appear, expected result)
CASES = [
 ("TM01", T1, "Valid", "Add a valid task", ADD + ["8"], ["added successfully with ID 1"], "Task saved with ID 1"),
 ("TM02", T1, "Invalid", "Empty title", ["1", "   ", "A", "B", "1", "8"], ["cannot be empty", "ID 1"], "Error, then asks again"),
 ("TM03", T1, "Invalid", "Empty description", ["1", "A", "", "B", "1", "8"], ["cannot be empty", "ID 1"], "Error, then asks again"),
 ("TM04", T1, "Invalid", "Invalid category", ["1", "A", "B", "Sports", "Work", "8"], ["invalid category", "ID 1"], "Error, then asks again"),
 ("TM05", T1, "Boundary", "View empty task list", ["2", "8"], ["No tasks available."], "Empty-list message"),
 ("TM06", T1, "Valid", "Search existing task by ID", ADD + ["3", "1", "8"], ["Title       : Read book"], "Task details shown"),
 ("TM07", T1, "Valid", "Search by title, other case", ADD + ["3", "READ", "8"], ["Title       : Read book"], "Task details shown"),
 ("TM08", T1, "Invalid", "Search missing task", ADD + ["3", "xyz", "8"], ["Task not found."], "Not-found message"),
 ("TM09", T1, "Valid", "Update status", ADD + ["4", "1", "Completed", "7", "8"], ["updated to Completed", "Completed tasks : 1"], "Status becomes Completed"),
 ("TM10", T1, "Invalid", "Update unknown ID", ["4", "99", "8"], ["invalid or unavailable task ID"], "Error message"),
 ("TM11", T1, "Invalid", "Invalid status", ADD + ["4", "1", "Done", "2", "8"], ["invalid status", "updated to Completed"], "Error, then asks again"),
 ("TM12", T1, "Valid", "Delete a task", ADD + ["5", "1", "2", "8"], ["deleted successfully", "No tasks available."], "Task removed"),
 ("TM13", T1, "Invalid", "Delete non-numeric ID", ["5", "abc", "8"], ["invalid or unavailable task ID"], "Error message"),
 ("TM14", T1, "Valid", "Filter by category", ADD + ["6", "Study", "6", "Health", "8"], ["Title       : Read book", "No tasks found in Health."], "Only matching tasks"),
 ("TM15", T1, "Boundary", "Count with no tasks", ["7", "8"], ["Total tasks     : 0"], "All counts are 0"),
 ("TM16", T1, "Invalid", "Invalid menu option", ["9", "abc", "8"], ["Invalid choice", "Goodbye!"], "Error, menu repeats"),
 ("TM17", T1, "Valid", "Exit", ["8"], ["Goodbye!"], "Program ends"),
 ("SA01", T2, "Valid", "Multiple valid tasks", ["2", "A", "Study", "Pending", "B", "Work", "Completed"], ["Total tasks           : 2"], "Report for 2 tasks"),
 ("SA02", T2, "Boundary", "Zero tasks", ["0"], ["No tasks to analyze.", "0.00%"], "0 tasks, 0.00%"),
 ("SA03", T2, "Invalid", "Empty title", ["1", "  ", "A", "Study", "Pending"], ["title cannot be empty", "Total tasks           : 1"], "Error, then asks again"),
 ("SA04", T2, "Invalid", "Invalid category", ["1", "A", "Gym", "Health", "Pending"], ["invalid category", "Health   : 1"], "Error, then asks again"),
 ("SA05", T2, "Invalid", "Invalid status", ["1", "A", "Study", "Done", "Completed"], ["invalid status", "100.00%"], "Error, then asks again"),
 ("SA06", T2, "Invalid", "Count is text or negative", ["two", "-1", "0"], ["whole number", "cannot be negative"], "Both rejected"),
 ("SA07", T2, "Boundary", "All completed", ["2", "A", "Study", "Completed", "B", "Work", "Completed"], ["100.00%"], "100.00%"),
 ("SA08", T2, "Boundary", "All pending", ["2", "A", "Study", "Pending", "B", "Work", "Pending"], [": 0.00%"], "0.00%"),
 ("SA09", T2, "Valid", "Mixed statuses", ["3", "A", "Study", "Completed", "B", "Work", "Pending", "C", "Health", "Pending"], ["33.33%"], "33.33%"),
 ("SA10", T2, "Valid", "Same category repeated", ["3", "A", "Study", "Pending", "B", "study", "Pending", "C", "STUDY", "Completed"], ["Study    : 3"], "Study count is 3"),
]


def unit_cases():
    tm.tasks[:] = [{"id": 1, "title": "Read book", "status": "Pending", "category": "Study"}]
    s = sa.analyze_tasks([{"title": "A", "category": "Work", "status": "Completed"},
                          {"title": "B", "category": "Work", "status": "Pending"}])
    return [
        ("U01", 'find_by_id("1")', "Read book", tm.find_by_id("1")["title"]),
        ("U02", 'find_by_id("5")', None, tm.find_by_id("5")),
        ("U03", 'search_matches("  ")', [], tm.search_matches("  ")),
        ("U04", 'len(search_matches("book"))', 1, len(tm.search_matches("book"))),
        ("U05", "analyze_tasks([])['percentage']", 0.0, sa.analyze_tasks([])["percentage"]),
        ("U06", "1 of 2 completed: percentage", 50.0, s["percentage"]),
        ("U07", "Work category count", 2, s["categories"]["Work"]),
        ("U08", "pending list", ["B"], s["pending"]),
    ]


def main():
    results = {"unit": [], "cases": []}
    for uid, name, expected, actual in unit_cases():
        results["unit"].append([uid, name, repr(expected), repr(actual), "Pass" if expected == actual else "Fail"])
    for cid, program, kind, scenario, lines, needles, expected in CASES:
        done = run(program, lines)
        missing = [n for n in needles if n not in done.stdout]
        ok = not missing and done.returncode == 0
        actual = "Output showed: " + "; ".join(f"`{' '.join(n.split())}`" for n in needles) if ok else f"Missing: {missing} {done.stderr[-200:]}"
        results["cases"].append([cid, program, kind, scenario, expected, actual, "Pass" if ok else "Fail"])

    rows = results["unit"] + results["cases"]
    for row in rows:
        print(row[0], row[-1])
    passed = sum(row[-1] == "Pass" for row in rows)
    print(f"{passed}/{len(rows)} passed")
    if "--json" in sys.argv:
        print("JSON:" + json.dumps(results))
    sys.exit(0 if passed == len(rows) else 1)


if __name__ == "__main__":
    main()
