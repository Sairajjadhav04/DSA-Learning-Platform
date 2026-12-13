
from flask import Flask, render_template, request, jsonify
from collections import deque

app = Flask(__name__)

# -------------------------
# DATA STRUCTURES
# -------------------------

stack = []
queue = deque()


# -------------------------
# HOME PAGE
# -------------------------

@app.route("/")
def home():
    return render_template("index.html")


# -------------------------
# STACK PAGE
# -------------------------

@app.route("/stack")
def stack_page():
    return render_template("stack.html")


# -------------------------
# QUEUE PAGE
# -------------------------

@app.route("/queue")
def queue_page():
    return render_template("queue.html")


# -------------------------
# LINKED LIST PAGE
# -------------------------

@app.route("/linked-list")
def linked_list_page():
    return render_template("linked_list.html")


# -------------------------
# STACK API
# -------------------------

@app.route("/api/stack", methods=["GET", "POST", "DELETE"])
def stack_operations():

    if request.method == "POST":

        data = request.get_json(silent=True) or {}

        if "value" not in data or str(data["value"]).strip() == "":
            return jsonify({"error": "Please enter a value"}), 400

        value = data["value"]
        stack.append(value)

        return jsonify({
            "message": f"{value} pushed successfully",
            "stack": stack
        })

    elif request.method == "DELETE":

        if not stack:
            return jsonify({"error": "Stack is empty"}), 400

        removed = stack.pop()

        return jsonify({
            "message": f"{removed} popped successfully",
            "stack": stack
        })

    return jsonify({
        "stack": stack,
        "top": stack[-1] if stack else None,
        "is_empty": len(stack) == 0
    })


# -------------------------
# QUEUE API
# -------------------------

@app.route("/api/queue", methods=["GET", "POST", "DELETE"])
def queue_operations():

    if request.method == "POST":

        data = request.get_json(silent=True) or {}

        if "value" not in data or str(data["value"]).strip() == "":
            return jsonify({"error": "Please enter a value"}), 400

        value = data["value"]
        queue.append(value)

        return jsonify({
            "message": f"{value} added to Queue successfully",
            "queue": list(queue),
            "front": queue[0],
            "rear": queue[-1]
        })

    elif request.method == "DELETE":

        if not queue:
            return jsonify({"error": "Queue is empty"}), 400

        removed = queue.popleft()

        return jsonify({
            "message": f"{removed} removed from Queue successfully",
            "queue": list(queue),
            "front": queue[0] if queue else None,
            "rear": queue[-1] if queue else None
        })

    return jsonify({
        "queue": list(queue),
        "front": queue[0] if queue else None,
        "rear": queue[-1] if queue else None,
        "peek": queue[0] if queue else None,
        "is_empty": len(queue) == 0
    })


# -------------------------
# RUN FLASK APPLICATION
# -------------------------

if __name__ == "__main__":
    app.run(debug=True)
