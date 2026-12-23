
from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

# Simple in-memory task storage
# Tasks reset when the application restarts.
tasks = []
next_task_id = 1

HTML_PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>Student Task Tracker</title>

    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 760px;
            margin: 40px auto;
            padding: 0 18px;
            background: #f4f6f9;
            color: #222;
        }

        h1 {
            color: #243b53;
        }

        .dashboard {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 12px;
            margin: 20px 0;
        }

        .stat-card {
            background: white;
            padding: 18px 10px;
            border-radius: 10px;
            text-align: center;
            box-shadow: 0 2px 10px #00000012;
        }

        .stat-card h2 {
            margin: 0;
            font-size: 28px;
        }

        .stat-card p {
            margin: 8px 0 0;
            color: #718096;
        }

        .total {
            color: #1769aa;
        }

        .completed-count {
            color: #176b3a;
        }

        .pending-count {
            color: #d97706;
        }

        .panel {
            background: white;
            padding: 22px;
            border-radius: 10px;
            box-shadow: 0 2px 10px #00000012;
        }

        form.add-form {
            display: flex;
            gap: 8px;
        }

        input[name="task"] {
            flex: 1;
            padding: 11px;
            border: 1px solid #ccd4dd;
            border-radius: 6px;
        }

        button {
            padding: 10px 14px;
            border: 0;
            border-radius: 6px;
            cursor: pointer;
        }

        .add-button {
            background: #1769aa;
            color: white;
        }

        ul {
            padding: 0;
            list-style: none;
        }

        li {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 12px;
            padding: 12px 0;
            border-bottom: 1px solid #e8edf2;
        }

        .task-name {
            overflow-wrap: anywhere;
        }

        .completed {
            color: #718096;
            text-decoration: line-through;
        }

        .actions {
            display: flex;
            gap: 6px;
            flex-shrink: 0;
        }

        .complete-button {
            background: #d9f2e3;
            color: #176b3a;
        }

        .delete-button {
            background: #fde2e2;
            color: #a52222;
        }

        .empty {
            color: #718096;
        }

        @media (max-width: 520px) {
            .dashboard {
                grid-template-columns: 1fr;
            }

            li {
                align-items: flex-start;
                flex-direction: column;
            }

            form.add-form {
                flex-direction: column;
            }
        }
    </style>
</head>

<body>

    <h1>Student Task Tracker - Version 2</h1>

    <p>Organize your daily tasks and improve your productivity!</p>

    <!-- Task Counter Dashboard -->

    <div class="dashboard">

        <div class="stat-card">
            <h2 class="total">{{ total_tasks }}</h2>
            <p>Total Tasks</p>
        </div>

        <div class="stat-card">
            <h2 class="completed-count">{{ completed_tasks }}</h2>
            <p>Completed</p>
        </div>

        <div class="stat-card">
            <h2 class="pending-count">{{ pending_tasks }}</h2>
            <p>Pending</p>
        </div>

    </div>

    <div class="panel">

        <h2>Add a task</h2>

        <form class="add-form" method="POST"
              action="{{ url_for('add_task') }}">

            <input
                type="text"
                name="task"
                placeholder="Enter a task"
                maxlength="120"
                required
            >

            <button class="add-button" type="submit">
                Add Task
            </button>

        </form>

        <h2>My Tasks ({{ tasks|length }})</h2>

        {% if tasks %}

            <ul>

            {% for item in tasks %}

                <li>

                    <span class="task-name
                        {% if item.completed %}completed{% endif %}">

                        {{ item.name }}

                        {% if item.completed %}
                            (Completed)
                        {% else %}
                            (Pending)
                        {% endif %}

                    </span>

                    <span class="actions">

                        {% if not item.completed %}

                            <form method="POST"
                                  action="{{ url_for('complete_task', task_id=item.id) }}">

                                <button class="complete-button" type="submit">
                                    Mark Complete
                                </button>

                            </form>

                        {% endif %}

                        <form method="POST"
                              action="{{ url_for('delete_task', task_id=item.id) }}">

                            <button class="delete-button" type="submit">
                                Delete
                            </button>

                        </form>

                    </span>

                </li>

            {% endfor %}

            </ul>

        {% else %}

            <p class="empty">
                No tasks yet. Add your first task above.
            </p>

        {% endif %}

    </div>

</body>
</html>
"""


@app.route("/", methods=["GET"])
def home():

    total_tasks = len(tasks)

    completed_tasks = sum(
        1 for task in tasks if task["completed"]
    )

    pending_tasks = total_tasks - completed_tasks

    return render_template_string(
        HTML_PAGE,
        tasks=tasks,
        total_tasks=total_tasks,
        completed_tasks=completed_tasks,
        pending_tasks=pending_tasks
    )


@app.route("/add", methods=["POST"])
def add_task():

    global next_task_id

    task_name = request.form.get("task", "").strip()

    if task_name:

        tasks.append({
            "id": next_task_id,
            "name": task_name,
            "completed": False
        })

        next_task_id += 1

    return redirect(url_for("home"))


@app.route("/complete/<int:task_id>", methods=["POST"])
def complete_task(task_id):

    for task in tasks:

        if task["id"] == task_id:

            task["completed"] = True
            break

    return redirect(url_for("home"))


@app.route("/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):

    global tasks

    tasks = [
        task for task in tasks
        if task["id"] != task_id
    ]

    return redirect(url_for("home"))


if __name__ == "__main__":

    # 0.0.0.0 allows Docker to access the application.
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )
