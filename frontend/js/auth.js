import { supabase } from "./supabase.js";
import { apiRequest } from "./api.js";

document.getElementById("loginForm")?.addEventListener("submit", async (e) => {
  e.preventDefault();

  const email = emailInput.value;
  const password = passwordInput.value;
  const btn = document.getElementById("loginBtn");
  const btnText = btn.querySelector(".btn-text");
  const btnLoader = btn.querySelector(".btn-loader");

  try {
    // Show loading state
    btn.disabled = true;
    btnText.style.display = "none";
    btnLoader.style.display = "inline-block";

    const { data, error } = await supabase.auth.signInWithPassword({
      email,
      password
    });

    if (error) throw error;

    localStorage.setItem("access_token", data.session.access_token);

    const me = await apiRequest("/auth/me");
    localStorage.setItem("role", me.role);
    localStorage.setItem("user_name", me.name || me.email);

    window.location.href = "dashboard.html";
  } catch (error) {
    alert(error.message || "Login failed. Please try again.");
    
    // Reset button state
    btn.disabled = false;
    btnText.style.display = "inline";
    btnLoader.style.display = "none";
  }
});

export function logout() {
  localStorage.clear();
  window.location.href = "index.html";
}