
const API_URL = "http://127.0.0.1:5000";

async function loadTasks() {
    const taskList = document.getElementById("taskList");

    try {
        const response = await fetch(`${API_URL}/tasks`);

        if (!response.ok) {
            throw new Error("Unable to load tasks");
        }

        const tasks = await response.json();
        taskList.innerHTML = "";

        if (tasks.length === 0) {
            taskList.innerHTML = "<li>No tasks available.</li>";
            return;
        }

        tasks.forEach(task => {
            const li = document.createElement("li");
            li.className = "task-item";

            const info = document.createElement("span");
            info.className = "task-info";

            const title = document.createElement("strong");
            title.textContent = task.title;

            if (task.status === "Completed") {
                title.classList.add("completed");
            }

            const status = document.createElement("small");
            status.textContent = ` (${task.status})`;

            info.append(title, status);

            const actions = document.createElement("div");
            actions.className = "actions";

            if (task.status !== "Completed") {
                const completeButton = document.createElement("button");
                completeButton.textContent = "Complete";
                completeButton.className = "complete-btn";
                completeButton.onclick = () => updateTask(task.id);
                actions.appendChild(completeButton);
            }

            const deleteButton = document.createElement("button");
            deleteButton.textContent = "Delete";
            deleteButton.className = "delete-btn";
            deleteButton.onclick = () => deleteTask(task.id);

            actions.appendChild(deleteButton);
            li.append(info, actions);
            taskList.appendChild(li);
        });

    } catch (error) {
        taskList.textContent = "Error loading tasks. Check the backend.";
        console.error(error);
    }
}

async function addTask() {
    const input = document.getElementById("taskInput");
    const title = input.value.trim();

    if (!title) {
        alert("Please enter a task.");
        return;
    }

    try {
        const response = await fetch(`${API_URL}/tasks`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ title })
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error || "Unable to add task");
        }

        input.value = "";
        loadTasks();

    } catch (error) {
        alert(error.message);
    }
}

async function updateTask(id) {
    try {
        const response = await fetch(`${API_URL}/tasks/${id}`, {
            method: "PUT",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ status: "Completed" })
        });

        if (!response.ok) {
            throw new Error("Unable to update task");
        }

        loadTasks();

    } catch (error) {
        alert(error.message);
    }
}

async function deleteTask(id) {
    if (!confirm("Are you sure you want to delete this task?")) {
        return;
    }

    try {
        const response = await fetch(`${API_URL}/tasks/${id}`, {
            method: "DELETE"
        });

        if (!response.ok) {
            throw new Error("Unable to delete task");
        }

        loadTasks();

    } catch (error) {
        alert(error.message);
    }
}

loadTasks();

