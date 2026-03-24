/**
 * Simple calculator app for Devin Test Playground.
 */

const history = [];

function calculate() {
    const num1 = parseFloat(document.getElementById("num1").value);
    const num2 = parseFloat(document.getElementById("num2").value);
    const operator = document.getElementById("operator").value;

    let result;
    let symbol;

    switch (operator) {
        case "add":
            result = num1 + num2;
            symbol = "+";
            break;
        case "subtract":
            result = num1 - num2;
            symbol = "-";
            break;
        case "multiply":
            result = num1 * num2;
            symbol = "x";
            break;
        case "divide":
            if (num2 === 0) {
                document.getElementById("result").textContent = "Error: Division by zero!";
                return;
            }
            result = num1 / num2;
            symbol = "/";
            break;
        default:
            return;
    }

    const entry = `${num1} ${symbol} ${num2} = ${result}`;
    history.push(entry);

    document.getElementById("result").textContent = `Result: ${result}`;
    updateHistory();
}

function updateHistory() {
    const list = document.getElementById("history-list");
    list.innerHTML = "";

    history.forEach(function (entry) {
        const li = document.createElement("li");
        li.textContent = entry;
        list.appendChild(li);
    });
}

function clearHistory() {
    history.length = 0;
    updateHistory();
}
