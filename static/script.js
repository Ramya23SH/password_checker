document.getElementById("password").addEventListener("input", function() {
    const password = this.value;

    fetch("/check", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ password: password })
    })
    .then(res => res.json())
    .then(data => {
        // Show text strength
        document.getElementById("result").textContent = "Strength: " + data.strength;

        // Update suggestions
        const suggestionsList = document.getElementById("suggestions");
        suggestionsList.innerHTML = "";
        data.suggestions.forEach(s => {
            const li = document.createElement("li");
            li.textContent = s;
            suggestionsList.appendChild(li);
        });

        // Strength bar logic
        const strengthBar = document.getElementById("strengthBar");
        let width = 0;
        let color = "red";

        if (data.strength === "Weak") {
            width = 33;
            color = "red";
        } else if (data.strength === "Medium") {
            width = 66;
            color = "orange";
        } else if (data.strength === "Strong") {
            width = 100;
            color = "green";
        }

        strengthBar.style.width = width + "%";
        strengthBar.style.background = color;
    });
});
