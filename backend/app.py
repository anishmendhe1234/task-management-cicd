from flask import Flask, request, jsonify
from flask_cors import CORS
from db import get_db_connection

app = Flask(__name__)
CORS(app)


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "application": "Task Management API"
    }), 200


@app.route("/health/db", methods=["GET"])
def database_health():
    try:
        db = get_db_connection()
        db.close()

        return jsonify({
            "database": "connected"
        }), 200

    except Exception:
        return jsonify({
            "database": "disconnected"
        }), 503


@app.route("/tasks", methods=["GET"])
def get_tasks():
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM tasks ORDER BY id DESC")
    tasks = cursor.fetchall()

    cursor.close()
    db.close()

    return jsonify(tasks), 200


@app.route("/tasks/<int:task_id>", methods=["GET"])
def get_task(task_id):
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM tasks WHERE id = %s",
        (task_id,)
    )

    task = cursor.fetchone()

    cursor.close()
    db.close()

    if task is None:
        return jsonify({"error": "Task not found"}), 404

    return jsonify(task), 200


@app.route("/tasks", methods=["POST"])
def create_task():
    data = request.get_json(silent=True) or {}
    title = data.get("title", "").strip()

    if not title:
        return jsonify({"error": "Title is required"}), 400

    db = get_db_connection()
    cursor = db.cursor()

    cursor.execute(
        "INSERT INTO tasks (title, status) VALUES (%s, %s)",
        (title, "Pending")
    )

    db.commit()
    task_id = cursor.lastrowid

    cursor.close()
    db.close()

    return jsonify({
        "message": "Task created",
        "id": task_id
    }), 201


@app.route("/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    data = request.get_json(silent=True) or {}
    status = data.get("status")

    if status not in ["Pending", "Completed"]:
        return jsonify({"error": "Invalid status"}), 400

    db = get_db_connection()
    cursor = db.cursor()

    cursor.execute(
        "UPDATE tasks SET status = %s WHERE id = %s",
        (status, task_id)
    )

    updated = cursor.rowcount
    db.commit()

    cursor.close()
    db.close()

    if updated == 0:
        return jsonify({"error": "Task not found"}), 404

    return jsonify({"message": "Task updated"}), 200


@app.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    db = get_db_connection()
    cursor = db.cursor()

    cursor.execute(
        "DELETE FROM tasks WHERE id = %s",
        (task_id,)
    )

    deleted = cursor.rowcount
    db.commit()

    cursor.close()
    db.close()

    if deleted == 0:
        return jsonify({"error": "Task not found"}), 404

    return jsonify({"message": "Task deleted"}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
