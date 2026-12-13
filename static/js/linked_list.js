
// Singly Linked List
let linkedList = [];

// Get HTML elements
const valueInput = document.getElementById("linkedListValue");
const positionInput = document.getElementById("linkedListPosition");
const display = document.getElementById("linkedListDisplay");
const message = document.getElementById("linkedListMessage");


// Display Linked List
function updateLinkedList() {

    display.innerHTML = "";

    if (linkedList.length === 0) {
        display.textContent = "Linked List is empty";
        return;
    }

    linkedList.forEach((value, index) => {

        const node = document.createElement("div");
        node.className = "queue-element";
        node.textContent = value;

        display.appendChild(node);

        if (index !== linkedList.length - 1) {
            const arrow = document.createElement("span");
            arrow.textContent = " → ";
            display.appendChild(arrow);
        }

    });

    const nullNode = document.createElement("span");
    nullNode.textContent = " → NULL";
    display.appendChild(nullNode);
}


// Get Value
function getValue() {

    const value = valueInput.value.trim();

    if (value === "") {
        message.textContent = "Please enter a value";
        return null;
    }

    return value;
}


// Get Position (1-based)
function getPosition() {

    const position = Number(positionInput.value);

    if (
        positionInput.value.trim() === "" ||
        !Number.isInteger(position) ||
        position < 1
    ) {
        message.textContent = "Please enter a valid position";
        return null;
    }

    return position;
}


// Insert at Beginning
function insertAtBeginning() {

    const value = getValue();

    if (value === null) return;

    linkedList.unshift(value);

    updateLinkedList();

    message.textContent = value + " inserted at beginning";

    valueInput.value = "";
}


// Insert at End
function insertAtEnd() {

    const value = getValue();

    if (value === null) return;

    linkedList.push(value);

    updateLinkedList();

    message.textContent = value + " inserted at end";

    valueInput.value = "";
}


// Insert at Position
function insertAtPosition() {

    const value = getValue();
    if (value === null) return;

    const position = getPosition();
    if (position === null) return;

    if (position > linkedList.length + 1) {
        message.textContent = "Invalid position";
        return;
    }

    linkedList.splice(position - 1, 0, value);

    updateLinkedList();

    message.textContent =
        value + " inserted at position " + position;

    valueInput.value = "";
    positionInput.value = "";
}


// Delete at Beginning
function deleteAtBeginning() {

    if (linkedList.length === 0) {
        message.textContent = "Linked List is empty";
        return;
    }

    const removed = linkedList.shift();

    updateLinkedList();

    message.textContent = removed + " deleted from beginning";
}


// Delete at End
function deleteAtEnd() {

    if (linkedList.length === 0) {
        message.textContent = "Linked List is empty";
        return;
    }

    const removed = linkedList.pop();

    updateLinkedList();

    message.textContent = removed + " deleted from end";
}


// Delete at Position
function deleteAtPosition() {

    if (linkedList.length === 0) {
        message.textContent = "Linked List is empty";
        return;
    }

    const position = getPosition();
    if (position === null) return;

    if (position > linkedList.length) {
        message.textContent = "Invalid position";
        return;
    }

    const removed = linkedList.splice(position - 1, 1)[0];

    updateLinkedList();

    message.textContent =
        removed + " deleted from position " + position;

    positionInput.value = "";
}


// Search Node
function searchNode() {

    const value = getValue();
    if (value === null) return;

    const index = linkedList.indexOf(value);

    if (index !== -1) {
        message.textContent =
            value + " found at position " + (index + 1);
    } else {
        message.textContent = value + " not found";
    }
}


// Traverse Linked List
function traverseList() {

    if (linkedList.length === 0) {
        message.textContent = "Linked List is empty";
        return;
    }

    message.textContent =
        "Traversal: " + linkedList.join(" → ") + " → NULL";
}


// Clear Linked List
function clearLinkedList() {

    linkedList = [];

    updateLinkedList();

    message.textContent = "Linked List cleared successfully";
}


// Initial Display
updateLinkedList();
