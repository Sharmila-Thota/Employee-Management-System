
const API_URL = "http://127.0.0.1:8000";


// ===============================
// USER REGISTRATION
// ===============================

const registerForm = document.getElementById("registerForm");

if (registerForm) {

    registerForm.addEventListener("submit", async function(event) {

        event.preventDefault();

        const username = document.getElementById("username").value.trim();
        const email = document.getElementById("email").value.trim();
        const password = document.getElementById("password").value;

        if (password.length < 8) {
            alert("Password must be at least 8 characters long.");
            return;
        }

        const userData = {
            username: username,
            email: email,
            password: password
        };

        try {

            const response = await fetch(`${API_URL}/auth/register`, {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify(userData)
            });

            const result = await response.json();

            if (response.ok) {

                alert("Registration Successful! Please Login.");
                registerForm.reset();
                window.location.href = "login.html";

            } else {

                alert(result.detail || "Registration Failed!");

            }

        } catch (error) {

            alert("Unable to connect to the server.");

        }

    });

}



// ===============================
// USER LOGIN
// ===============================

const loginForm = document.getElementById("loginForm");

if (loginForm) {

    loginForm.addEventListener("submit", async function(event) {

        event.preventDefault();

        const username = document.getElementById("username").value;
        const password = document.getElementById("password").value;

        const loginData = {
            username: username,
            password: password
        };

        try {

            const response = await fetch(`${API_URL}/auth/login`, {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify(loginData)
            });

            const result = await response.json();

            if (response.ok) {

                localStorage.setItem("access_token", result.access_token);
                window.location.href = "dashboard.html";

            } else {

                document.getElementById("message").textContent =
                    result.detail || "Invalid username or password.";

            }

        } catch (error) {

            document.getElementById("message").textContent =
                "Unable to connect to the server.";

        }

    });

}



// ===============================
// RESET PASSWORD
// ===============================

// const resetPasswordForm = document.getElementById("resetPasswordForm");

// if (resetPasswordForm) {

//     resetPasswordForm.addEventListener("submit", async function(event) {

//         event.preventDefault();

//         const email = document.getElementById("email").value.trim();

//         const newPassword = document.getElementById("newPassword").value;

//         const confirmPassword = document.getElementById("confirmPassword").value;

//         const message = document.getElementById("message");

//         message.textContent = "";
//         message.style.color = "red";


//         // Check password length

//         if (newPassword.length < 8) {

//             message.textContent = "Password must be at least 8 characters long.";
//             return;

//         }


//         // Check confirm password

//         if (newPassword !== confirmPassword) {

//             message.textContent = "Passwords do not match.";
//             return;

//         }


//         // Send request to backend

//         try {

//             const response = await fetch(`${API_URL}/auth/reset-password`, {

//                 method: "POST",

//                 headers: {
//                     "Content-Type": "application/json"
//                 },

//                 body: JSON.stringify({
//                     email: email,
//                     new_password: newPassword
//                 })

//             });


//             const result = await response.json();


//             if (response.ok) {

//                 message.style.color = "green";

//                 message.textContent = "Password reset successful!";

//                 resetPasswordForm.reset();

//                 setTimeout(function() {
//                     window.location.href = "login.html";
//                 }, 2000);

//             } else {

//                 message.style.color = "red";

//                 message.textContent =
//                     result.detail || "Password reset failed.";

//             }

//         } catch (error) {

//             message.style.color = "red";

//             message.textContent = "Unable to connect to the server.";

//         }

//     });

// }

// ===============================
// RESET PASSWORD
// ===============================

const resetPasswordForm = document.getElementById("resetPasswordForm");

if (resetPasswordForm) {

    const token = new URLSearchParams(window.location.search).get("token");

    const message = document.getElementById("message");

    if (!token) {

        message.style.color = "red";
        message.textContent = "Invalid reset link. Please request a new password reset link.";

        resetPasswordForm.querySelector("button[type='submit']").disabled = true;

    } else {

        resetPasswordForm.addEventListener("submit", async function(event) {

            event.preventDefault();

            const newPassword = document.getElementById("newPassword").value;
            const confirmPassword = document.getElementById("confirmPassword").value;

            message.textContent = "";
            message.style.color = "red";

            if (newPassword.length < 8) {
                message.textContent = "Password must be at least 8 characters long.";
                return;
            }

            if (newPassword !== confirmPassword) {
                message.textContent = "Passwords do not match.";
                return;
            }

            try {

                const response = await fetch(`${API_URL}/auth/reset-password`, {

                    method: "POST",

                    headers: {
                        "Content-Type": "application/json"
                    },

                    body: JSON.stringify({
                        token: token,
                        new_password: newPassword
                    })

                });

                const result = await response.json();

                if (response.ok) {

                    message.style.color = "green";
                    message.textContent = "Password reset successful! Please login.";

                    resetPasswordForm.reset();

                    resetPasswordForm.querySelector("button[type='submit']").disabled = true;

                    setTimeout(function() {
                        window.location.href = "login.html";
                    }, 2000);

                } else {

                    message.textContent =
                        result.detail || "Password reset failed.";

                }

            } catch (error) {

                message.textContent = "Unable to connect to the server.";

            }

        });

    }

}



// ===============================
// FORGOT PASSWORD
// ===============================

const forgotPasswordForm = document.getElementById("forgotPasswordForm");

if (forgotPasswordForm) {

    forgotPasswordForm.addEventListener("submit", async function(event) {

        event.preventDefault();

        const email = document.getElementById("email").value.trim();
        const message = document.getElementById("message");

        message.style.color = "red";
        message.textContent = "";

        try {

            const response = await fetch(`${API_URL}/auth/forgot-password`, {

                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    email: email
                })

            });

            const result = await response.json();

            if (response.ok) {

                message.style.color = "green";

                message.textContent =
                    "If your email is registered, you will receive a password reset link.";

                forgotPasswordForm.reset();

            } else {

                message.textContent =
                    result.detail || "Unable to send reset link.";

            }

        } catch (error) {

            message.textContent = "Unable to connect to the server.";

        }

    });

}
