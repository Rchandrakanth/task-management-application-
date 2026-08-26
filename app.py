from flask import Flask, jsonify, request, render_template

app = Flask(__name__)

tasks = [
    {
        "id": 1,
        "title": "Learn Docker",
        "completed": False
    },
    {
        "id": 2,
        "title": "Learn Kubernetes",
        "completed": False
    }
]


@app.route("/")
def home():
    return render_template("index.html", tasks=tasks)


@app.route("/api/tasks", methods=["GET"])
def get_tasks():
    return jsonify(tasks)


@app.route("/api/tasks", methods=["POST"])
def create_task():

    data = request.get_json()

    new_task = {
        "id": len(tasks) + 1,
        "title": data["title"],
        "completed": False
    }

    tasks.append(new_task)

    return jsonify(new_task), 201


@app.route("/api/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):

    global tasks

    tasks = [
        task for task in tasks
        if task["id"] != task_id
    ]

    return jsonify({
        "message": "Task deleted successfully"
    })


@app.route("/api/tasks/<int:task_id>/complete", methods=["PUT"])
def complete_task(task_id):

    for task in tasks:

        if task["id"] == task_id:

            task["completed"] = True

            return jsonify(task)

    return jsonify({
        "error": "Task not found"
    }), 404


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000
    )
