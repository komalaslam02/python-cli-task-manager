// Tests the browser preview in a simulated DOM.  Setup: npm install jsdom   Run: node tests/web_preview_test.js
const fs = require("fs"), path = require("path"), { JSDOM } = require("jsdom");
const html = fs.readFileSync(path.join(__dirname, "..", "index.html"), "utf8");
const load = () => new JSDOM(html, { runScripts: "dangerously" }).window;
const out = [];
const check = (id, scenario, expected, actual) => out.push([id, scenario, expected, actual, actual.includes(expected) ? "Pass" : "Fail"]);
const T = (w, id) => w.document.getElementById(id).textContent;
const fire = (w, id, type = "click") => w.document.getElementById(id).dispatchEvent(new w.Event(type, { bubbles: true }));
const set = (w, id, v) => { w.document.getElementById(id).value = v; };
const add = (w, t, d, c) => { set(w, "title", t); set(w, "desc", d); set(w, "cat", c); fire(w, "addBtn"); };
const counts = w => `${T(w,"cTotal")}/${T(w,"cPending")}/${T(w,"cDone")}`;

let w = load();
check("WP01", "Page opens with empty task list", "No tasks available.", T(w, "list"));
add(w, "Complete Python project", "Build both programs", "Study");
check("WP02", "Add a valid task", "Task added successfully with ID 1.", T(w, "tmMsg"));
check("WP02b", "Counts after adding (total/pending/completed)", "1/1/0", counts(w));
add(w, "  ", "Desc", "Work");
check("WP03", "Empty title is rejected", "title cannot be empty", T(w, "tmMsg"));
add(w, "Title", "   ", "Work");
check("WP04", "Empty description is rejected", "description cannot be empty", T(w, "tmMsg"));
add(w, "Title", "Desc", "");
check("WP05", "No category selected is rejected", "valid category", T(w, "tmMsg"));
check("WP05b", "Rejected tasks are not added", "1/1/0", counts(w));
set(w, "search", "PYTHON"); fire(w, "search", "input");
check("WP06", "Search by title (any letter case)", "Complete Python project", T(w, "list"));
set(w, "search", "1"); fire(w, "search", "input");
check("WP07", "Search by task ID", "Complete Python project", T(w, "list"));
set(w, "search", "xyz"); fire(w, "search", "input");
check("WP08", "Search for a missing task", "Task not found.", T(w, "list"));
set(w, "search", ""); fire(w, "search", "input");
[...w.document.querySelectorAll("#list button")].find(b => b.textContent.startsWith("Mark")).click();
check("WP09", "Update status to Completed", "updated to Completed", T(w, "tmMsg"));
check("WP09b", "Counts after update", "1/0/1", counts(w));
set(w, "filter", "Health"); fire(w, "filter", "change");
check("WP10", "Filter by a category with no tasks", "No tasks found in Health.", T(w, "list"));
set(w, "filter", "Study"); fire(w, "filter", "change");
check("WP10b", "Filter by Study shows the task", "Complete Python project", T(w, "list"));
set(w, "filter", "All"); fire(w, "filter", "change");
[...w.document.querySelectorAll("#list button")].find(b => b.textContent === "Delete").click();
check("WP11", "Delete a task", "deleted successfully", T(w, "tmMsg"));
check("WP11b", "List is empty after delete", "No tasks available.", T(w, "list"));
add(w, "Second", "Task", "Personal");
check("WP12", "Deleted ID is not reused", "with ID 2.", T(w, "tmMsg"));

w = load(); set(w, "count", "abc"); fire(w, "makeBtn");
check("WP13", "Analyzer rejects text as count", "whole number", T(w, "anMsg"));
set(w, "count", "-1"); fire(w, "makeBtn");
check("WP14", "Analyzer rejects negative count", "cannot be negative", T(w, "anMsg"));
set(w, "count", "0"); fire(w, "makeBtn");
check("WP15", "Zero tasks", "No tasks to analyze.", T(w, "rNote"));
check("WP15b", "Zero tasks percentage", "0.00%", T(w, "rPct"));

function analyzer(entries) {
  const win = load(); set(win, "count", String(entries.length)); fire(win, "makeBtn");
  win.document.querySelectorAll("#forms .row").forEach((r, i) => {
    r.querySelector(".rt").value = entries[i][0]; r.querySelector(".rc").value = entries[i][1]; r.querySelector(".rs").value = entries[i][2]; });
  fire(win, "genBtn"); return win;
}
w = analyzer([["", "Study", "Pending"]]);
check("WP16", "Analyzer rejects empty title", "title cannot be empty", T(w, "anMsg"));
w = analyzer([["A", "", "Pending"]]);
check("WP16b", "Analyzer rejects missing category", "valid category", T(w, "anMsg"));
w = analyzer([["A", "Study", ""]]);
check("WP16c", "Analyzer rejects missing status", "valid status", T(w, "anMsg"));
w = analyzer([["Write report", "Work", "Completed"], ["Revise loops", "Study", "Pending"], ["Drink water", "Health", "Pending"]]);
check("WP17", "Mixed statuses give 33.33%", "33.33%", T(w, "rPct"));
check("WP17b", "Mixed: completed/pending counts", "1/2", `${T(w,"rDone")}/${T(w,"rPending")}`);
w = analyzer([["A", "Study", "Completed"], ["B", "Work", "Completed"]]);
check("WP18", "All completed gives 100%", "100.00%", T(w, "rPct"));
w = analyzer([["A", "Study", "Pending"], ["B", "Work", "Pending"]]);
check("WP19", "All pending gives 0%", "0.00%", T(w, "rPct"));
w = analyzer([["A", "Study", "Pending"], ["B", "Study", "Pending"], ["C", "Study", "Completed"]]);
check("WP20", "Same category repeated", "3", T(w, "cat-Study"));
w = load(); fire(w, "sampleBtn"); fire(w, "genBtn");
check("WP21", "Sample data button builds the 33.33% report", "33.33%", T(w, "rPct"));

out.forEach(r => console.log(r[0], r[4]));
const n = out.filter(r => r[4] === "Pass").length;
console.log(`${n}/${out.length} passed`);
if (process.argv.includes("--json")) console.log("JSON:" + JSON.stringify(out.map(r => [r[0], r[1], r[2], r[4]])));
process.exit(n === out.length ? 0 : 1);
