
// Get elements from HTML
const input = document.getElementById("stackValue");
const display = document.getElementById("stackDisplay");
const message = document.getElementById("message");
const size = document.getElementById("stackSize");

// Display stack elements
function updateStack(stack) {

    display.innerHTML = "";

    if (stack.length === 0) {
        display.textContent = "Stack is empty";
    } else {

        // Display the top element first
        [...stack].reverse().forEach((value, index) => {

            const element = document.createElement("div");

            element.className = "stack-element";

            element.textContent =
                `${value}${index === 0 ? " (TOP)" : ""}`;

            display.appendChild(element);

        });
    }

    size.textContent = stack.length;
}

// Push operation
async function pushElement() {

    const value = input.value.trim();

    if (value === "") {
        message.textContent = "Please enter a value";
        return;
    }

    try {

        const response = await fetch("/api/stack", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                value: value
            })

        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error);
        }

        updateStack(data.stack);

        message.textContent = data.message;

        input.value = "";
        input.focus();

    } catch (error) {

        message.textContent = error.message;

    }
}

// Pop operation
async function popElement() {

    try {

        const response = await fetch("/api/stack", {
            method: "DELETE"
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error);
        }

        updateStack(data.stack);

        message.textContent = data.message;

    } catch (error) {

        message.textContent = error.message;

    }
}

// Load existing stack when page opens
async function loadStack() {

    try {

        const response = await fetch("/api/stack");
        const data = await response.json();

        updateStack(data.stack);

    } catch (error) {

        message.textContent = "Unable to load stack";

    }
}

// Initial loading
loadStack();