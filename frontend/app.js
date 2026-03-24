/**
 * Simple calculator app for Devin Test Playground.
 * All calculations are performed by the backend API.
 */

const API_BASE = "http://localhost:8000";

async function calculate() {
    const num1 = parseFloat(document.getElementById("num1").value);
    const num2 = parseFloat(document.getElementById("num2").value);
    const operator = document.getElementById("operator").value;

    const resultDiv = document.getElementById("result");
    resultDiv.textContent = "Calculating...";

    try {
        const response = await fetch(`${API_BASE}/api/calculate`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ num1, num2, operator }),
        });

        if (!response.ok) {
            const error = await response.json();
            resultDiv.textContent = `Error: ${error.detail}`;
            return;
        }

        const data = await response.json();
        resultDiv.textContent = `Result: ${data.result}`;
        await loadHistory();
    } catch (err) {
        resultDiv.textContent = `Error: Cannot connect to backend (${err.message})`;
    }
}

async function loadHistory() {
    try {
        const response = await fetch(`${API_BASE}/api/history`);
        if (!response.ok) return;

        const data = await response.json();
        const list = document.getElementById("history-list");
        list.innerHTML = "";

        data.history.forEach(function (entry) {
            const li = document.createElement("li");
            li.textContent = entry;
            list.appendChild(li);
        });
    } catch (err) {
        console.error("Failed to load history:", err);
    }
}

async function clearHistory() {
    try {
        await fetch(`${API_BASE}/api/history`, { method: "DELETE" });
        await loadHistory();
    } catch (err) {
        console.error("Failed to clear history:", err);
    }
}

// Load history on page load
document.addEventListener("DOMContentLoaded", loadHistory);
