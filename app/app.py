"""
Simple To-Do List API built with Flask.
Used as a sample application to demonstrate a full DevOps pipeline:
Docker -> GitHub Actions CI/CD -> (optional) deployment.
"""
from flask import Flask, jsonify, request
import os

app = Flask(__name__)

# In-memory "database" (kept simple on purpose - this app exists to
# demonstrate DevOps tooling, not database design)
todos = [
    {"id": 1, "task": "Learn Docker", "done": False},
    {"id": 2, "task": "Set up CI/CD", "done": False},
    {"id": 3, "task": "Get hired as a DevOps Engineer", "done": False},
]


@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to the To-Do List API",
        "endpoints": {
            "GET /health": "health check (used by Docker HEALTHCHECK)",
            "GET /todos": "list all todos",
            "POST /todos": "create a todo, e.g. {\"task\": \"Buy milk\"}",
            "PUT /todos/<id>": "update a todo, e.g. {\"done\": true}",
            "DELETE /todos/<id>": "delete a todo",
        }
    })


@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200


@app.route("/todos", methods=["GET"])
def get_todos():
    return jsonify(todos)


@app.route("/todos", methods=["POST"])
def create_todo():
    data = request.get_json(silent=True) or {}
    task = data.get("task")
    if not task:
        return jsonify({"error": "task is required"}), 400

    new_id = max([t["id"] for t in todos], default=0) + 1
    new_todo = {"id": new_id, "task": task, "done": False}
    todos.append(new_todo)
    return jsonify(new_todo), 201


@app.route("/todos/<int:todo_id>", methods=["PUT"])
def update_todo(todo_id):
    data = request.get_json(silent=True) or {}
    for todo in todos:
        if todo["id"] == todo_id:
            todo["task"] = data.get("task", todo["task"])
            todo["done"] = data.get("done", todo["done"])
            return jsonify(todo)
    return jsonify({"error": "todo not found"}), 404


@app.route("/todos/<int:todo_id>", methods=["DELETE"])
def delete_todo(todo_id):
    global todos
    before = len(todos)
    todos = [t for t in todos if t["id"] != todo_id]
    if len(todos) == before:
        return jsonify({"error": "todo not found"}), 404
    return jsonify({"message": "deleted"}), 200


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
