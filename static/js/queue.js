
// Get elements from HTML
const input = document.getElementById("queueValue");
const display = document.getElementById("queueDisplay");
const message = document.getElementById("queueMessage");

const front = document.getElementById("queueFront");
const rear = document.getElementById("queueRear");
const size = document.getElementById("queueSize");

// Display Queue elements
function updateQueue(queue) {

    display.innerHTML = "";

    if (queue.length === 0) {

        display.textContent = "Queue is empty";

    } else {

        queue.forEach((value, index) => {

            const element = document.createElement("div");

            element.className = "queue-element";

            element.textContent = value;

            display.appendChild(element);

        });

    }

    // Update FRONT, REAR and Queue Size
    front.textContent = queue.length > 0 ? queue[0] : "-";

    rear.textContent = queue.length > 0
        ? queue[queue.length - 1]
        : "-";

    size.textContent = queue.length;
}

// Enqueue operation
async function enqueueElement() {

    const value = input.value.trim();

    if (value === "") {

        message.textContent = "Please enter a value";
        return;

    }

    try {

        const response = await fetch("/api/queue", {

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

        updateQueue(data.queue);

        message.textContent = data.message;

        input.value = "";
        input.focus();

    } catch (error) {

        message.textContent = error.message;

    }

}

// Dequeue operation
async function dequeueElement() {

    try {

        const response = await fetch("/api/queue", {

            method: "DELETE"

        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error);
        }

        updateQueue(data.queue);

        message.textContent = data.message;

    } catch (error) {

        message.textContent = error.message;

    }

}

// Load existing Queue when page opens
async function loadQueue() {

    try {

        const response = await fetch("/api/queue");

        const data = await response.json();

        updateQueue(data.queue);

    } catch (error) {

        message.textContent = "Unable to load Queue";

    }

}

// Initial loading
loadQueue();