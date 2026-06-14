from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

todos = []

HOME_HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Todo App</title>

    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css"
          rel="stylesheet">

    <style>
        body{
            background:#f4f6f9;
        }
        .container{
            max-width:700px;
        }
    </style>
</head>
<body>

<div class="container mt-5">

    <div class="card shadow p-4">

        <h2 class="text-center mb-4">
            Flask Todo App
        </h2>

        <form action="/add" method="POST">

            <div class="input-group mb-3">

                <input type="text"
                       name="task"
                       class="form-control"
                       placeholder="Enter a task"
                       required>

                <button class="btn btn-primary">
                    Add Task
                </button>

            </div>

        </form>

        <ul class="list-group">

            {% for task in todos %}

            <li class="list-group-item d-flex justify-content-between align-items-center">

                {{ task }}

                <div>
                    <a href="/edit/{{ loop.index0 }}"
                       class="btn btn-warning btn-sm">
                       Edit
                    </a>

                    <a href="/delete/{{ loop.index0 }}"
                       class="btn btn-danger btn-sm">
                       Delete
                    </a>
                </div>

            </li>

            {% endfor %}

        </ul>

    </div>

</div>

</body>
</html>
"""

EDIT_HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Edit Task</title>

    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css"
          rel="stylesheet">
</head>
<body>

<div class="container mt-5">

    <div class="card shadow p-4">

        <h2 class="mb-3">Edit Task</h2>

        <form method="POST">

            <input type="text"
                   name="task"
                   value="{{ task }}"
                   class="form-control mb-3"
                   required>

            <button class="btn btn-success">
                Update
            </button>

            <a href="/"
               class="btn btn-secondary">
               Back
            </a>

        </form>

    </div>

</div>

</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HOME_HTML, todos=todos)

@app.route('/add', methods=['POST'])
def add():
    task = request.form.get('task')

    if task:
        todos.append(task)

    return redirect(url_for('home'))

@app.route('/delete/<int:id>')
def delete(id):
    if 0 <= id < len(todos):
        todos.pop(id)

    return redirect(url_for('home'))

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):

    if id >= len(todos):
        return redirect(url_for('home'))

    if request.method == 'POST':
        todos[id] = request.form['task']
        return redirect(url_for('home'))

    return render_template_string(
        EDIT_HTML,
        task=todos[id]
    )

if __name__ == "__main__":
    app.run(debug=True)