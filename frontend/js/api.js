const API_BASE = "http://127.0.0.1:8000";

export async function apiRequest(endpoint, method = "GET", body = null) {
  const token = localStorage.getItem("access_token");

  const options = {
    method,
    headers: {
      "Content-Type": "application/json",
      "Authorization": "Bearer " + token
    }
  };

  if (body) options.body = JSON.stringify(body);

  const res = await fetch(API_BASE + endpoint, options);

  if (res.status === 401 || res.status === 403) {
    alert("Unauthorized");
    throw new Error("Unauthorized");
  }

  if (res.status === 204) return null;

  if (!res.ok) {
    let errorMessage = `Request failed with status ${res.status}`;
    try {
      const errorData = await res.json();
      errorMessage = errorData.detail || errorData.message || errorMessage;
    } catch {
      // If response is not JSON, use status text
      errorMessage = res.statusText || errorMessage;
    }
    console.error(`API Error (${res.status}):`, errorMessage);
    throw new Error(errorMessage);
  }


  return res.json();
}
