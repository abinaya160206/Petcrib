/**
 * auth.js - Shared authentication logic for PetCrib
 */

document.addEventListener("DOMContentLoaded", () => {
    updateAuthUI();
});

function updateAuthUI() {
    const isLoggedIn = localStorage.getItem("isLoggedIn") === "true";
    const userName = localStorage.getItem("userName") || "User";
    const authLinksDiv = document.querySelector(".auth-links");

    if (!authLinksDiv) return;

    if (isLoggedIn) {
        // Find existing Register and Login links
        const registerLink = Array.from(authLinksDiv.querySelectorAll("a")).find(a => a.textContent.includes("Register"));
        const loginLink = Array.from(authLinksDiv.querySelectorAll("a")).find(a => a.textContent.includes("Login"));

        if (registerLink) registerLink.style.display = "none";
        
        if (loginLink) {
            loginLink.textContent = "Dashboard";
            loginLink.href = "/dashboard/";
            loginLink.classList.remove("auth-link"); // Optional: styling
            loginLink.style.fontWeight = "700";
        }

        // Add a dedicated Logout link if it doesn't exist
        if (!authLinksDiv.querySelector(".logout-trigger")) {
            const logoutBtn = document.createElement("a");
            logoutBtn.textContent = "Logout";
            logoutBtn.href = "#";
            logoutBtn.className = "auth-link logout-trigger";
            logoutBtn.style.color = "#ff4d4d"; // Reddish for logout
            logoutBtn.addEventListener("click", (e) => {
                e.preventDefault();
                logoutUser();
            });
            // Insert before the donate button or just append
            const donateBtn = authLinksDiv.querySelector(".btn-donate");
            if (donateBtn) {
                authLinksDiv.insertBefore(logoutBtn, donateBtn);
            } else {
                authLinksDiv.appendChild(logoutBtn);
            }
        }

        // Update the profile icon link to point to dashboard
        const profileIcons = authLinksDiv.querySelectorAll(".btn-donate");
        const profileIcon = Array.from(profileIcons).find(btn => btn.textContent.includes("👤"));
        if (profileIcon) {
            profileIcon.href = "/dashboard/";
            profileIcon.title = `Logged in as ${userName}`;
        }
    }
}

function logoutUser() {
    localStorage.clear();
    alert("You have been logged out.");
    window.location.href = "/";
}

// Global logout function for inline onclick handlers
window.logout = logoutUser;
