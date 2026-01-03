import { apiRequest } from "./api.js";

window.checkIn = async () => {
  await apiRequest("/attendance/check-in", "POST");
  alert("Checked in");
};

window.checkOut = async () => {
  await apiRequest("/attendance/check-out", "POST");
  alert("Checked out");
};

window.applyLeave = async () => {
  await apiRequest("/leaves/apply", "POST", {
    start_date: start.value,
    end_date: end.value,
    leave_type: type.value
  });
  alert("Leave applied");
};

(async function loadPayroll() {
  try {
    const data = await apiRequest("/payroll/me");
    payroll.textContent = JSON.stringify(data, null, 2);
  } catch {
    payroll.textContent = "No payroll found";
  }
})();
