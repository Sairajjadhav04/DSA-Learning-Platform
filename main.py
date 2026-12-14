
from pathlib import Path
from flask import Flask, render_template, request, jsonify
from collections import deque
from code_folder import tree_backend

app = Flask(__name__)

# TREE OBJECT
tree = tree_backend.BinarySearchTree()


# -------------------------
# LINKED LIST NODE
# -------------------------

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# -------------------------
# SINGLY LINKED LIST
# -------------------------

class LinkedList:

    def __init__(self):
        self.head = None

    def to_list(self):
        result = []
        current = self.head

        while current:
            result.append(current.data)
            current = current.next

        return result

    def insert_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head

        while current.next:
            current = current.next

        current.next = new_node

    def insert_position(self, data, position):
        if position < 1 or position > len(self.to_list()) + 1:
            return False

        if position == 1:
            self.insert_beginning(data)
            return True

        new_node = Node(data)
        current = self.head

        for _ in range(position - 2):
            current = current.next

        new_node.next = current.next
        current.next = new_node

        return True

    def delete_beginning(self):
        if self.head is None:
            return None

        removed = self.head.data
        self.head = self.head.next

        return removed

    def delete_end(self):
        if self.head is None:
            return None

        if self.head.next is None:
            removed = self.head.data
            self.head = None
            return removed

        current = self.head

        while current.next.next:
            current = current.next

        removed = current.next.data
        current.next = None

        return removed

    def delete_position(self, position):
        if position < 1 or position > len(self.to_list()):
            return None

        if position == 1:
            return self.delete_beginning()

        current = self.head

        for _ in range(position - 2):
            current = current.next

        removed = current.next.data
        current.next = current.next.next

        return removed

    def search(self, data):
        current = self.head
        position = 1

        while current:
            if str(current.data) == str(data):
                return position

            current = current.next
            position += 1

        return None

    def clear(self):
        self.head = None


linked_list = LinkedList()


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
# HEAP PAGE
# -------------------------

@app.route("/heap")
def heap_page():

    content_path = (
        Path(__file__).parent
        / "content"
        / "txt_files"
        / "heap_using_python.txt"
    )

    with open(content_path, "r", encoding="utf-8") as file:
        heap_content = file.read()

    return render_template(
        "heap.html",
        heap_content=heap_content
    )


# -------------------------
# TREE PAGE
# -------------------------

@app.route("/tree")
def tree_page():
    return render_template("tree.html")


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
# LINKED LIST API
# -------------------------

@app.route("/api/linked-list", methods=["GET", "POST", "DELETE"])
def linked_list_operations():
    if request.method == "GET":
        return jsonify({
            "linked_list": linked_list.to_list(),
            "length": len(linked_list.to_list())
        })

    data = request.get_json(silent=True) or {}

    if request.method == "POST":

        operation = data.get("operation")
        value = data.get("value")
        position = data.get("position")

        if operation in [
            "insert_beginning",
            "insert_end",
            "insert_position",
            "search"
        ]:
            if value is None or str(value).strip() == "":
                return jsonify({"error": "Please enter a value"}), 400

        if operation == "insert_beginning":
            linked_list.insert_beginning(value)

        elif operation == "insert_end":
            linked_list.insert_end(value)

        elif operation == "insert_position":
            if not isinstance(position, int) or isinstance(position, bool):
                return jsonify({"error": "Position must be an integer"}), 400

            if not linked_list.insert_position(value, position):
                return jsonify({"error": "Invalid position"}), 400

        elif operation == "delete_beginning":
            removed = linked_list.delete_beginning()

            if removed is None:
                return jsonify({"error": "Linked List is empty"}), 400

            return jsonify({
                "message": f"{removed} deleted from beginning",
                "linked_list": linked_list.to_list()
            })

        elif operation == "delete_end":
            removed = linked_list.delete_end()

            if removed is None:
                return jsonify({"error": "Linked List is empty"}), 400

            return jsonify({
                "message": f"{removed} deleted from end",
                "linked_list": linked_list.to_list()
            })

        elif operation == "delete_position":
            if not isinstance(position, int) or isinstance(position, bool):
                return jsonify({"error": "Position must be an integer"}), 400

            removed = linked_list.delete_position(position)

            if removed is None:
                return jsonify({"error": "Invalid position or empty list"}), 400

            return jsonify({
                "message": f"{removed} deleted from position {position}",
                "linked_list": linked_list.to_list()
            })

        elif operation == "search":
            found_position = linked_list.search(value)

            if found_position is None:
                return jsonify({"error": f"{value} not found"}), 404

            return jsonify({
                "message": f"{value} found at position {found_position}",
                "position": found_position,
                "linked_list": linked_list.to_list()
            })

        elif operation == "traverse":
            return jsonify({
                "message": "Traversal: " + " -> ".join(
                    map(str, linked_list.to_list())
                ) + " -> NULL",
                "linked_list": linked_list.to_list()
            })

        elif operation == "clear":
            linked_list.clear()

        else:
            return jsonify({"error": "Invalid operation"}), 400

        return jsonify({
            "message": "Operation completed successfully",
            "linked_list": linked_list.to_list(),
            "length": len(linked_list.to_list())
        })


# -------------------------
# TREE API
# -------------------------

def get_tree_response(message=None):

    response = {
        "tree": tree.get_tree(),
        "inorder": tree.inorder(),
        "preorder": tree.preorder(),
        "postorder": tree.postorder()
    }

    if message:
        response["message"] = message

    return response


def get_tree_value():

    data = request.get_json(silent=True) or {}

    if "value" not in data or str(data["value"]).strip() == "":
        return None, (jsonify({
            "success": False,
            "message": "Please enter a value."
        }), 400)

    try:
        value = int(data["value"])

    except (TypeError, ValueError):
        return None, (jsonify({
            "success": False,
            "message": "Please enter a valid integer."
        }), 400)

    return value, None


# GET TREE
@app.route("/api/tree", methods=["GET"])
def get_tree():

    return jsonify(get_tree_response())


# INSERT NODE
@app.route("/api/tree/insert", methods=["POST"])
def insert_tree_node():

    value, error_response = get_tree_value()

    if error_response:
        return error_response

    if tree.search(value):
        return jsonify({
            "success": False,
            "message": f"{value} already exists. Duplicate values are not allowed."
        }), 400

    tree.insert(value)

    return jsonify({
        "success": True,
        **get_tree_response(f"{value} inserted successfully.")
    })


# SEARCH NODE
@app.route("/api/tree/search", methods=["POST"])
def search_tree_node():

    value, error_response = get_tree_value()

    if error_response:
        return error_response

    found = tree.search(value)

    return jsonify({
        "success": True,
        "found": found,
        "message": (
            f"{value} found in the tree."
            if found else f"{value} was not found in the tree."
        )
    })


# DELETE NODE
@app.route("/api/tree/delete", methods=["POST"])
def delete_tree_node():

    value, error_response = get_tree_value()

    if error_response:
        return error_response

    if not tree.search(value):
        return jsonify({
            "success": False,
            "message": f"{value} does not exist in the tree."
        }), 404

    tree.delete(value)

    return jsonify({
        "success": True,
        **get_tree_response(f"{value} deleted successfully.")
    })


# CLEAR TREE
@app.route("/api/tree/clear", methods=["POST"])
def clear_tree():

    tree.clear()

    return jsonify({
        "success": True,
        **get_tree_response("Tree cleared successfully.")
    })


# -------------------------
# RUN FLASK APPLICATION
# -------------------------

if __name__ == "__main__":
    app.run(debug=True)
