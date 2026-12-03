document.addEventListener("DOMContentLoaded", function () {

    const form = document.querySelector("form");
    const button = document.querySelector("button");

    // Form submission handling
    if (form) {
        form.addEventListener("submit", function () {

            if (button) {
                button.textContent = "Analyzing Security Event...";
                button.disabled = true;
            }

        });
    }

    // Highlight threat levels
    const threatCells = document.querySelectorAll("td");

    threatCells.forEach(function (cell) {

        const level = cell.textContent.trim().toUpperCase();

        if (level === "HIGH") {
            cell.style.color = "#ff666e";
            cell.style.fontWeight = "bold";
        }

        else if (level === "MEDIUM") {
            cell.style.color = "#ffca65";
            cell.style.fontWeight = "bold";
        }

        else if (level === "LOW") {
            cell.style.color = "#48e0a5";
            cell.style.fontWeight = "bold";
        }

    });

    console.log("CyberSentinel Dashboard Loaded Successfully");

});