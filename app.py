from flask import Flask, render_template_string, request, redirect, url_for

app = Flask(__name__)

# In-memory task list
tasks = []

HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>Python Todo App</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; }
        ul { list-style-type: none; padding: 0; }
        li { margin-bottom: 10px; display: flex; align-items: center; }
        .completed { text-decoration: line-through; color: gray; }
        form { display: inline; }
        input[type="text"] { padding: 5px; width: 200px; }
        button { margin-left: 5px; padding: 5px 10px; cursor: pointer; }
    </style>
</head>
<body>
    <h1>Todo List</h1>
    <form action="{{ url_for('add_task') }}" method="post">
        <input type="text" name="task" placeholder="Enter a new task" required>
        <button type="submit">Add Task</button>
    </form>
    <ul>
        {% for task in tasks %}
            <li>
                <span class="{{ 'completed' if task.completed else '' }}">{{ task.content }}</span>
                {% if not task.completed %}
                    <form action="{{ url_for('complete_task', task_id=loop.index0) }}" method="post">
                        <button type="submit">Complete</button>
                    </form>
                {% endif %}
                <form action="{{ url_for('delete_task', task_id=loop.index0) }}" method="post">
                    <button type="submit">Delete</button>
                </form>
            </li>
        {% endfor %}
    </ul>
</body>
</html>
'''

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE, tasks=tasks)

@app.route('/add', methods=['POST'])
def add_task():
    task_content = request.form.get('task')
    if task_content:
        tasks.append({'content': task_content, 'completed': False})
    return redirect(url_for('index'))

@app.route('/complete/<int:task_id>', methods=['POST'])
def complete_task(task_id):
    if 0 <= task_id < len(tasks):
        tasks[task_id]['completed'] = True
    return redirect(url_for('index'))

@app.route('/delete/<int:task_id>', methods=['POST'])
def delete_task(task_id):
    if 0 <= task_id < len(tasks):
        tasks.pop(task_id)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
