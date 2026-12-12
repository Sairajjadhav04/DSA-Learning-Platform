from pathlib import Path 
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# ---------------- HOME AND DSA PAGES ----------------

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/stack")
def stack_page():
    return render_template("stack.html")

@app.route("/queue")
def queue_page():
    return render_template("queue.html")

@app.route("/linked-list")
def linked_list_page():
    return render_template("linked_list.html")

# ---------------- STACK DATA STRUCTURE ----------------

stack = []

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

    return jsonify({"stack": stack})

# ---------------- RUN APPLICATION ----------------

if __name__ == "__main__":
    app.run(debug=True)