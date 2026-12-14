
const API_URL = "http://127.0.0.1:8000";

const token = localStorage.getItem("access_token");

if (!token) {
    window.location.replace("login.html");
}

// Logout
function logout() {
    localStorage.removeItem("access_token");
    window.location.replace("login.html");
}

// Check login session only
async function loadDashboard() {
    try {
        const response = await fetch(`${API_URL}/auth/me`, {
            method: "GET",
            headers: {
                "Authorization": `Bearer ${token}`
            }
        });

        if (!response.ok) {
            localStorage.removeItem("access_token");
            window.location.replace("login.html");
            return;
        }

    } catch (error) {
        console.error("Login verification failed:", error);
    }
}

if (token) {
    loadDashboard();
}

// Prevent back button after logout
window.addEventListener("pageshow", function () {
    if (!localStorage.getItem("access_token")) {
        window.location.replace("login.html");
    }
});
