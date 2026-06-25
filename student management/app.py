from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse, RedirectResponse

app = FastAPI()

students = [
    {"id": 101, "name": "Priya", "class_name": "AI&DS III", "mark": 95},
    {"id": 102, "name": "Arun", "class_name": "AI&DS III", "mark": 89}
]

@app.get("/", response_class=HTMLResponse)
def home():

    rows = ""

    for student in students:
        rows += f"""
        <tr>
            <td>{student['id']}</td>
            <td>{student['name']}</td>
            <td>{student['class_name']}</td>
            <td>{student['mark']}</td>
        </tr>
        """

    return f"""
<!DOCTYPE html>
<html>
<head>
<title>Student Management System</title>

<style>

body {{
    font-family: 'Segoe UI', sans-serif;
    background: linear-gradient(135deg,#667eea,#764ba2);
    margin: 0;
    padding: 30px;
}}

.container {{
    width: 90%;
    margin: auto;
    background: rgba(255,255,255,0.15);
    backdrop-filter: blur(10px);
    border-radius: 20px;
    padding: 25px;
    box-shadow: 0 8px 32px rgba(0,0,0,0.2);
}}

h1 {{
    text-align: center;
    color: white;
    font-size: 40px;
}}

.stats {{
    display: flex;
    justify-content: center;
    gap: 20px;
    margin-bottom: 25px;
}}

.card {{
    background: white;
    padding: 20px;
    border-radius: 15px;
    width: 180px;
    text-align: center;
    box-shadow: 0 4px 15px rgba(0,0,0,0.2);
}}

.card h2 {{
    color: #764ba2;
}}

form {{
    text-align: center;
    margin-bottom: 25px;
}}

input {{
    padding: 12px;
    margin: 8px;
    border-radius: 8px;
    border: none;
}}

button {{
    padding: 12px 20px;
    border: none;
    border-radius: 8px;
    background: #ff6b6b;
    color: white;
    cursor: pointer;
    font-weight: bold;
}}

button:hover {{
    background: #ff4757;
}}

table {{
    width: 100%;
    border-collapse: collapse;
    background: white;
    border-radius: 15px;
    overflow: hidden;
}}

th {{
    background: #4e54c8;
    color: white;
    padding: 15px;
}}

td {{
    padding: 12px;
    text-align: center;
}}

tr:nth-child(even) {{
    background: #f2f2f2;
}}

tr:hover {{
    background: #dfe6ff;
}}

</style>
</head>

<body>

<div class="container">

<h1>🎓 Student Management Dashboard</h1>

<div class="stats">
    <div class="card">
        <h2>{len(students)}</h2>
        <p>Total Students</p>
    </div>
</div>

<form action="/add" method="post">
    <input type="number" name="id" placeholder="Student ID" required>
    <input type="text" name="name" placeholder="Student Name" required>
    <input type="text" name="class_name" placeholder="Class" required>
    <input type="number" name="mark" placeholder="Mark" required>

    <button type="submit">➕ Add Student</button>
</form>

<table>
<tr>
    <th>ID</th>
    <th>Name</th>
    <th>Class</th>
    <th>Mark</th>
</tr>

{rows}

</table>

</div>

</body>
</html>
"""


@app.post("/add")
def add_student(
    id: int = Form(...),
    name: str = Form(...),
    class_name: str = Form(...),
    mark: int = Form(...)
):

    students.append(
        {
            "id": id,
            "name": name,
            "class_name": class_name,
            "mark": mark
        }
    )

    return RedirectResponse("/", status_code=303)