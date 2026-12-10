from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3, os
from datetime import datetime

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-secret-change-me")
DB_PATH = os.path.join(os.path.dirname(__file__), "bugbuddy.db")

# Small starter knowledge base. Expand this or connect an AI API later.
RULES = [
    {"language":"python","keywords":["syntaxerror","invalid syntax"],"title":"Python syntax error","meaning":"Python could not understand the structure of this line or nearby code.","checks":["Check missing or extra brackets: (), [], {}.","Check quotes around strings.","Check colons after if, for, while, def, and class.","Look at the line just before the reported line too."]},
    {"language":"python","keywords":["indentationerror","unexpected indent"],"title":"Python indentation error","meaning":"A line is indented in a way Python does not expect. Python uses indentation to define code blocks.","checks":["Use consistent indentation (commonly 4 spaces).","Align statements inside the same block.","Avoid mixing tabs and spaces."]},
    {"language":"python","keywords":["nameerror","is not defined"],"title":"Python name not defined","meaning":"Your code refers to a variable or function name that Python cannot find.","checks":["Check spelling and capitalization.","Make sure the variable is assigned before use.","Check whether the name is inside another function or scope."]},
    {"language":"python","keywords":["typeerror"],"title":"Python type error","meaning":"An operation or function received a value of an incompatible type.","checks":["Check the types of values involved.","Convert values when appropriate, for example int(text).","Check function arguments and return values."]},
    {"language":"python","keywords":["indexerror","list index out of range"],"title":"Python index error","meaning":"The code tried to access a list position that does not exist.","checks":["Remember that list indexes start at 0.","Check the list length before indexing.","Review loop boundaries; use range(len(items)) carefully."]},
    {"language":"c","keywords":["expected ';'","expected ;"],"title":"C missing semicolon","meaning":"The compiler expected a semicolon to end a statement.","checks":["Check the end of the statement immediately before the error.","C statements usually end with ;","Do not add a semicolon after every closing brace."]},
    {"language":"c","keywords":["undeclared","was not declared"],"title":"C undeclared identifier","meaning":"A variable or function is used before the compiler knows its declaration.","checks":["Declare the variable before using it.","Check spelling and capitalization.","Include the correct header for library functions."]},
    {"language":"c","keywords":["expected expression","expected identifier"],"title":"C syntax issue","meaning":"The compiler found code where a valid expression or identifier was expected.","checks":["Check commas, parentheses and semicolons nearby.","Check that operators have values on both sides.","Review the previous line for a missing symbol."]},
    {"language":"java","keywords":["cannot find symbol"],"title":"Java cannot find symbol","meaning":"Java cannot find the variable, method or class name used in this location.","checks":["Check spelling and capitalization.","Check whether the variable is in scope.","Check imports and class names."]},
    {"language":"javascript","keywords":["referenceerror"],"title":"JavaScript reference error","meaning":"The code refers to a name that is not available in the current scope.","checks":["Check spelling and capitalization.","Declare the variable with let, const or var.","Check scope and whether the code runs before initialization."]},
]

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_db() as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            language TEXT NOT NULL,
            error_text TEXT NOT NULL,
            explanation TEXT NOT NULL,
            created_at TEXT NOT NULL
        )""")

def explain_error(language, error_text):
    lang = (language or "other").lower()
    text = (error_text or "").lower()
    for rule in RULES:
        if rule["language"] == lang and any(k in text for k in rule["keywords"]):
            return rule
    return {
        "title":"General debugging checklist",
        "meaning":"BugBuddy does not have a specific explanation for this message yet. Use the checklist below to investigate it step by step.",
        "checks":["Read the complete error message, not only the last line.","Open the file and line number mentioned by the error.","Check the line above for a missing bracket, quote, comma or semicolon.","Temporarily simplify the expression and test one small change at a time.","Search the exact error text in your language's official documentation."]
    }

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error_text = ""
    language = "python"
    if request.method == "POST":
        language = request.form.get("language", "python")
        error_text = request.form.get("error_text", "").strip()
        if not error_text:
            flash("Please paste an error message first.", "error")
        elif len(error_text) > 5000:
            flash("Please keep the error message under 5,000 characters.", "error")
        else:
            result = explain_error(language, error_text)
            with get_db() as conn:
                conn.execute("INSERT INTO history(language,error_text,explanation,created_at) VALUES(?,?,?,?)",
                    (language, error_text, result["meaning"], datetime.now().strftime("%Y-%m-%d %H:%M")))
    return render_template("index.html", result=result, error_text=error_text, language=language)

@app.route("/history")
def history():
    with get_db() as conn:
        rows = conn.execute("SELECT * FROM history ORDER BY id DESC LIMIT 50").fetchall()
    return render_template("history.html", rows=rows)

@app.route("/history/<int:item_id>/delete", methods=["POST"])
def delete_history(item_id):
    with get_db() as conn:
        conn.execute("DELETE FROM history WHERE id=?", (item_id,))
    flash("Saved error removed.", "success")
    return redirect(url_for("history"))

@app.route("/health")
def health():
    return {"status":"ok", "app":"BugBuddy"}

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
