import os
import zipfile

# Folder structure
folder_name = "student_qna_website"
os.makedirs(folder_name, exist_ok=True)
os.makedirs(f"{folder_name}/templates", exist_ok=True)
os.makedirs(f"{folder_name}/static", exist_ok=True)

# Files content
files = {
    f"{folder_name}/app.py": """from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS questions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT NOT NULL,
            answer TEXT
        )
    ''')
    conn.commit()
    conn.close()

init_db()

@app.route('/')
def index():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute("SELECT id, question, answer FROM questions")
    data = c.fetchall()
    conn.close()
    return render_template('index.html', questions=data)

@app.route('/ask', methods=['POST'])
def ask():
    question = request.form['question']
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute("INSERT INTO questions (question) VALUES (?)", (question,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

@app.route('/admin', methods=['GET', 'POST'])
def admin():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    if request.method == 'POST':
        qid = request.form['qid']
        answer = request.form['answer']
        c.execute("UPDATE questions SET answer=? WHERE id=?", (answer, qid))
        conn.commit()
    c.execute("SELECT id, question, answer FROM questions")
    data = c.fetchall()
    conn.close()
    return render_template('admin.html', questions=data)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=3000)""",

    f"{folder_name}/requirements.txt": "Flask",
    f"{folder_name}/database.db": "",

    f"{folder_name}/templates/index.html": """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Student Q&A Hub</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">
</head>
<body>
    <h1>Welcome to Student Q&A Hub</h1>
    <form action="/ask" method="POST">
        <input type="text" name="question" placeholder="Ask your question..." required>
        <button type="submit">Submit</button>
    </form>
    <h2>Questions & Answers</h2>
    <ul>
        {% for q in questions %}
        <li>
            <strong>Q:</strong> {{ q[1] }} <br>
            <strong>A:</strong> {{ q[2] or "Not answered yet" }}
        </li>
        {% endfor %}
    </ul>
</body>
</html>""",

    f"{folder_name}/templates/admin.html": """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Admin Panel</title>
</head>
<body>
    <h1>Admin Panel</h1>
    <form method="POST">
        <input type="number" name="qid" placeholder="Question ID" required>
        <input type="text" name="answer" placeholder="Answer here" required>
        <button type="submit">Update Answer</button>
    </form>
    <h2>All Questions</h2>
    <ul>
        {% for q in questions %}
        <li>ID: {{ q[0] }} | Q: {{ q[1] }} | A: {{ q[2] or "Not answered yet" }}</li>
        {% endfor %}
    </ul>
</body>
</html>""",

    f"{folder_name}/static/style.css": """body { font-family: Arial, sans-serif; padding: 20px; max-width: 700px; margin: auto; }
input, button { padding: 10px; margin: 5px 0; }
ul { list-style: none; padding: 0; }
li { background: #f5f5f5; padding: 10px; margin: 5px 0; border-radius: 5px; }"""
}

# Write files
for path, content in files.items():
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

# Create ZIP
zipf = zipfile.ZipFile(f"{folder_name}.zip", 'w', zipfile.ZIP_DEFLATED)
for root, dirs, files_list in os.walk(folder_name):
    for file in files_list:
        zipf.write(os.path.join(root, file))
zipf.close()

print(f"ZIP created successfully: {folder_name}.zip")
