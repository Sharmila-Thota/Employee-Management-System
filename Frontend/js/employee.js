
const API_URL = "http://127.0.0.1:8000";
const token = localStorage.getItem("access_token");

const employeeForm = document.getElementById("employeeForm");
const employeeTableBody = document.getElementById("employeeTableBody");
const message = document.getElementById("message");

if (!token) {
    window.location.replace("login.html");
}

function logout() {
    localStorage.removeItem("access_token");
    window.location.replace("login.html");
}

function showMessage(text, isError = false) {
    message.textContent = text;
    message.style.color = isError ? "red" : "green";
}

async function getEmployees() {
    try {
        const response = await fetch(`${API_URL}/employees/`, {
            headers: {
                "Authorization": `Bearer ${token}`
            }
        });

        if (response.status === 401) {
            logout();
            return;
        }

        if (!response.ok) {
            throw new Error("Unable to fetch employees.");
        }

        const employees = await response.json();
        employeeTableBody.innerHTML = "";

        if (employees.length === 0) {
            const row = document.createElement("tr");
            const cell = document.createElement("td");

            cell.colSpan = 6;
            cell.textContent = "No employees added yet";

            row.appendChild(cell);
            employeeTableBody.appendChild(row);
            return;
        }

        employees.forEach(employee => {
            const row = document.createElement("tr");

            [
                employee.eid,
                employee.ename,
                employee.edept,
                employee.esalary,
                employee.ephone
            ].forEach(value => {
                const cell = document.createElement("td");
                cell.textContent = value;
                row.appendChild(cell);
            });

            const actionCell = document.createElement("td");

            const viewButton = document.createElement("button");
            viewButton.type = "button";
            viewButton.textContent = "View";
            viewButton.onclick = () => viewEmployee(employee.eid);

            const editButton = document.createElement("button");
            editButton.type = "button";
            editButton.textContent = "Edit";
            editButton.onclick = () => editEmployee(employee.eid);

            const deleteButton = document.createElement("button");
            deleteButton.type = "button";
            deleteButton.textContent = "Delete";
            deleteButton.className = "delete-btn";
            deleteButton.onclick = () => deleteEmployee(employee.eid);

            actionCell.append(viewButton, editButton, deleteButton);
            row.appendChild(actionCell);
            employeeTableBody.appendChild(row);
        });

    } catch (error) {
        showMessage(error.message, true);
    }
}

async function viewEmployee(eid) {
    try {
        const response = await fetch(`${API_URL}/employees/${eid}`, {
            headers: {
                "Authorization": `Bearer ${token}`
            }
        });

        if (!response.ok) {
            throw new Error("Employee not found.");
        }

        const employee = await response.json();

        alert(
            "Employee Details\n\n" +
            "ID: " + employee.eid + "\n" +
            "Name: " + employee.ename + "\n" +
            "Department: " + employee.edept + "\n" +
            "Salary: " + employee.esalary + "\n" +
            "Phone: " + employee.ephone
        );

    } catch (error) {
        showMessage(error.message, true);
    }
}

employeeForm.addEventListener("submit", async function(event) {
    event.preventDefault();

    const eid = document.getElementById("eid").value;

    const employeeData = {
        ename: document.getElementById("ename").value.trim(),
        edept: document.getElementById("edept").value,
        esalary: parseFloat(document.getElementById("esalary").value),
        ephone: document.getElementById("ephone").value.trim()
    };

    if (
        !employeeData.ename ||
        !employeeData.edept ||
        !employeeData.esalary ||
        !employeeData.ephone
    ) {
        showMessage("Please fill all fields.", true);
        return;
    }

    const url = eid
        ? `${API_URL}/employees/${eid}`
        : `${API_URL}/employees/`;

    const method = eid ? "PUT" : "POST";

    try {
        const response = await fetch(url, {
            method: method,
            headers: {
                "Content-Type": "application/json",
                "Authorization": `Bearer ${token}`
            },
            body: JSON.stringify(employeeData)
        });

        const result = await response.json();

        if (!response.ok) {
            showMessage(
                result.detail || "Employee operation failed.",
                true
            );
            return;
        }

        alert(
            eid
                ? "Employee updated successfully!"
                : "Employee added successfully!"
        );

        employeeForm.reset();
        document.getElementById("eid").value = "";
        document.getElementById("submitBtn").textContent = "Add Employee";

        showMessage("");
        await getEmployees();

    } catch (error) {
        showMessage("Unable to connect to server.", true);
    }
});

async function editEmployee(eid) {
    try {
        const response = await fetch(`${API_URL}/employees/${eid}`, {
            headers: {
                "Authorization": `Bearer ${token}`
            }
        });

        if (!response.ok) {
            throw new Error("Employee not found.");
        }

        const employee = await response.json();

        document.getElementById("eid").value = employee.eid;
        document.getElementById("ename").value = employee.ename;
        document.getElementById("edept").value = employee.edept;
        document.getElementById("esalary").value = employee.esalary;
        document.getElementById("ephone").value = employee.ephone;

        document.getElementById("submitBtn").textContent = "Update Employee";
        showMessage("Editing employee details.");

    } catch (error) {
        showMessage(error.message, true);
    }
}

async function deleteEmployee(eid) {
    if (!confirm("Are you sure you want to delete this employee?")) {
        return;
    }

    try {
        const response = await fetch(`${API_URL}/employees/${eid}`, {
            method: "DELETE",
            headers: {
                "Authorization": `Bearer ${token}`
            }
        });

        const result = await response.json();

        if (!response.ok) {
            showMessage(result.detail || "Unable to delete employee.", true);
            return;
        }

        alert("Employee deleted successfully!");
        await getEmployees();

    } catch (error) {
        showMessage("Unable to connect to server.", true);
    }
}

getEmployees();
