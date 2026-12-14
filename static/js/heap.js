
// ==========================================
// HEAP DATA STRUCTURE VISUALIZER
// ==========================================

let heap = [];
let heapType = "min";

const heapTypeSelect = document.getElementById("heapType");
const heapValueInput = document.getElementById("heapValue");

const insertBtn = document.getElementById("insertHeapBtn");
const extractBtn = document.getElementById("extractHeapBtn");
const peekBtn = document.getElementById("peekHeapBtn");
const clearBtn = document.getElementById("clearHeapBtn");

const heapTree = document.getElementById("heapTree");
const heapArray = document.getElementById("heapArray");

const heapMessage = document.getElementById("heapMessage");
const heapSize = document.getElementById("heapSize");
const heapRoot = document.getElementById("heapRoot");
const heapTypeStatus = document.getElementById("heapTypeStatus");


// ==========================================
// PRIORITY CHECK
// ==========================================

function hasHigherPriority(a, b) {
    return heapType === "min" ? a < b : a > b;
}


// ==========================================
// INSERT
// ==========================================

function insertHeap(value) {

    heap.push(value);

    let index = heap.length - 1;

    while (index > 0) {

        const parent = Math.floor((index - 1) / 2);

        if (hasHigherPriority(heap[index], heap[parent])) {

            [heap[index], heap[parent]] =
                [heap[parent], heap[index]];

            index = parent;

        } else {
            break;
        }
    }

    updateHeapDisplay();
    showMessage(value + " inserted successfully.");
}


// ==========================================
// EXTRACT ROOT
// ==========================================

function extractRoot() {

    if (heap.length === 0) {
        showMessage("Heap is empty!", true);
        return;
    }

    const removed = heap[0];

    if (heap.length === 1) {
        heap.pop();
    } else {
        heap[0] = heap.pop();
        heapifyDown(0);
    }

    updateHeapDisplay();
    showMessage("Extracted root: " + removed);
}


// ==========================================
// HEAPIFY DOWN
// ==========================================

function heapifyDown(index) {

    while (true) {

        const left = 2 * index + 1;
        const right = 2 * index + 2;

        let priorityIndex = index;

        if (
            left < heap.length &&
            hasHigherPriority(heap[left], heap[priorityIndex])
        ) {
            priorityIndex = left;
        }

        if (
            right < heap.length &&
            hasHigherPriority(heap[right], heap[priorityIndex])
        ) {
            priorityIndex = right;
        }

        if (priorityIndex === index) {
            break;
        }

        [heap[index], heap[priorityIndex]] =
            [heap[priorityIndex], heap[index]];

        index = priorityIndex;
    }
}


// ==========================================
// PEEK
// ==========================================

function peekRoot() {

    if (heap.length === 0) {
        showMessage("Heap is empty!", true);
        return;
    }

    showMessage("Root element: " + heap[0]);
}


// ==========================================
// CLEAR
// ==========================================

function clearHeap() {

    heap = [];

    updateHeapDisplay();
    showMessage("Heap cleared successfully.");
}


// ==========================================
// CHANGE HEAP TYPE
// ==========================================

heapTypeSelect.addEventListener("change", function () {

    heapType = this.value;

    const values = [...heap];

    heap = [];

    values.forEach(value => {
        insertHeapSilently(value);
    });

    updateHeapDisplay();

    showMessage(
        heapType === "min"
            ? "Switched to Min Heap."
            : "Switched to Max Heap."
    );
});


function insertHeapSilently(value) {

    heap.push(value);

    let index = heap.length - 1;

    while (index > 0) {

        const parent = Math.floor((index - 1) / 2);

        if (hasHigherPriority(heap[index], heap[parent])) {

            [heap[index], heap[parent]] =
                [heap[parent], heap[index]];

            index = parent;

        } else {
            break;
        }
    }
}


// ==========================================
// UPDATE DISPLAY
// ==========================================

function updateHeapDisplay() {

    heapSize.textContent = heap.length;

    heapRoot.textContent =
        heap.length ? heap[0] : "-";

    heapTypeStatus.textContent =
        heapType === "min" ? "Min Heap" : "Max Heap";

    renderHeapTree();
    renderHeapArray();
}


// ==========================================
// DRAW BINARY TREE WITH CONNECTING LINES
// ==========================================

function renderHeapTree() {

    heapTree.innerHTML = "";

    if (heap.length === 0) {

        heapTree.style.height = "120px";

        heapTree.innerHTML =
            '<p class="heap-empty">Your heap is empty.</p>';

        return;
    }

    const maxLevel = Math.floor(Math.log2(heap.length));
    const levelHeight = 110;
    const nodeSize = 48;

    const treeHeight = (maxLevel + 1) * levelHeight + 30;

    heapTree.style.height = treeHeight + "px";

    // SVG overlay for connecting lines
    const svgNS = "http://www.w3.org/2000/svg";

    const svg = document.createElementNS(svgNS, "svg");

    svg.setAttribute("class", "heap-lines");
    svg.setAttribute("viewBox", `0 0 1000 ${treeHeight}`);
    svg.setAttribute("preserveAspectRatio", "none");

    // Draw lines before nodes
    for (let i = 1; i < heap.length; i++) {

        const parentIndex = Math.floor((i - 1) / 2);

        const parentLevel =
            Math.floor(Math.log2(parentIndex + 1));

        const childLevel =
            Math.floor(Math.log2(i + 1));

        const parentPosition =
            parentIndex - (Math.pow(2, parentLevel) - 1);

        const childPosition =
            i - (Math.pow(2, childLevel) - 1);

        const parentCount = Math.pow(2, parentLevel);
        const childCount = Math.pow(2, childLevel);

        const x1 =
            ((parentPosition + 0.5) / parentCount) * 1000;

        const x2 =
            ((childPosition + 0.5) / childCount) * 1000;

        const y1 =
            parentLevel * levelHeight + 10 + nodeSize;

        const y2 =
            childLevel * levelHeight + 10;

        const line = document.createElementNS(svgNS, "line");

        line.setAttribute("x1", x1);
        line.setAttribute("y1", y1);

        line.setAttribute("x2", x2);
        line.setAttribute("y2", y2);

        line.setAttribute("class", "heap-connector");

        svg.appendChild(line);
    }

    heapTree.appendChild(svg);

    // Draw nodes
    heap.forEach((value, index) => {

        const level = Math.floor(Math.log2(index + 1));

        const firstIndex = Math.pow(2, level) - 1;

        const position = index - firstIndex;

        const totalNodes = Math.pow(2, level);

        const left =
            ((position + 0.5) / totalNodes) * 100;

        const node = document.createElement("div");

        node.className = "heap-tree-node";

        if (index === 0) {
            node.classList.add("heap-tree-root");
        }

        node.style.left = left + "%";
        node.style.top = (level * levelHeight + 10) + "px";

        const circle = document.createElement("div");

        circle.className = "heap-tree-value";
        circle.textContent = value;

        const label = document.createElement("span");

        label.className = "heap-tree-index";
        label.textContent = "Index: " + index;

        node.appendChild(circle);
        node.appendChild(label);

        heapTree.appendChild(node);
    });
}


// ==========================================
// ARRAY REPRESENTATION
// ==========================================

function renderHeapArray() {

    heapArray.innerHTML = "";

    if (heap.length === 0) {

        heapArray.innerHTML =
            '<span class="heap-empty">No elements</span>';

        return;
    }

    heap.forEach((value, index) => {

        const item = document.createElement("div");

        item.className = "heap-array-item";

        const number = document.createElement("strong");
        number.textContent = value;

        const position = document.createElement("span");
        position.textContent = "Index " + index;

        item.appendChild(number);
        item.appendChild(position);

        heapArray.appendChild(item);
    });
}


// ==========================================
// MESSAGE
// ==========================================

function showMessage(message, isError = false) {

    heapMessage.textContent = message;

    heapMessage.classList.toggle("error", isError);
}


// ==========================================
// BUTTON EVENTS
// ==========================================

insertBtn.addEventListener("click", function () {

    const value = heapValueInput.value.trim();

    if (value === "") {
        showMessage("Please enter a number.", true);
        return;
    }

    const number = Number(value);

    if (!Number.isFinite(number)) {
        showMessage("Enter a valid number.", true);
        return;
    }

    insertHeap(number);

    heapValueInput.value = "";
    heapValueInput.focus();
});

extractBtn.addEventListener("click", extractRoot);

peekBtn.addEventListener("click", peekRoot);

clearBtn.addEventListener("click", clearHeap);


// Enter key support
heapValueInput.addEventListener("keydown", function (event) {

    if (event.key === "Enter") {
        insertBtn.click();
    }
});


// Initial rendering
updateHeapDisplay();
