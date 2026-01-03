import { apiRequest } from "./api.js";

window.savePayroll = async () => {
  const userId = document.getElementById('userId').value.trim();
  const basic = document.getElementById('basic').value;
  const allow = document.getElementById('allow').value;
  const deduct = document.getElementById('deduct').value;

  // Validation
  if (!userId) {
    alert("⚠ Please enter employee User ID");
    return;
  }

  if (!basic || parseFloat(basic) < 0) {
    alert("⚠ Please enter a valid basic salary");
    return;
  }

  // UUID validation (basic check)
  const uuidPattern = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;
  if (!uuidPattern.test(userId)) {
    alert("⚠ Please enter a valid UUID format\n\nExample: 123e4567-e89b-12d3-a456-426614174000");
    return;
  }

  try {
    await apiRequest("/payroll", "POST", {
      user_id: userId,
      basic_salary: Number(basic),
      allowances: Number(allow) || 0,
      deductions: Number(deduct) || 0
    });
    
    alert("✓ Payroll saved successfully!");
    
    // Reset form
    document.getElementById('userId').value = '';
    document.getElementById('basic').value = '';
    document.getElementById('allow').value = '';
    document.getElementById('deduct').value = '';
    document.getElementById('totalSalary').textContent = '₹0.00';
  } catch (error) {
    alert("✗ Failed to save payroll: " + (error.message || "Please check the User ID and try again"));
  }
};

// Set admin name in header
const userName = localStorage.getItem('user_name');
if (userName) {
  const nameEl = document.getElementById('adminName');
  if (nameEl) nameEl.textContent = userName;
}