document.getElementById('generate-btn').addEventListener('click', async () => {
    const role = document.getElementById('role-select').value;
    const difficulty = document.querySelector('input[name="difficulty"]:checked').value;
    const btn = document.getElementById('generate-btn');
    const panel = document.getElementById('results-panel');
    const container = document.getElementById('questions-container');

    // Loading State
    btn.innerText = "Synthesizing AI Logic...";
    btn.disabled = true;

    try {
        const response = await fetch('/generate', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ role, difficulty })
        });

        const data = await response.json();

        // Update UI
        panel.style.display = 'block';
        container.innerHTML = "";

        data.questions.forEach((q, index) => {
            const div = document.createElement('div');
            div.className = 'question-card';
            div.innerHTML = `
                <span>QUESTION 0${index + 1}</span>
                <p>${q}</p>
            `;
            container.appendChild(div);
        });

        panel.scrollIntoView({ behavior: 'smooth' });

    } catch (error) {
        alert("Error: Generative engine unavailable.");
    } finally {
        btn.innerText = "Generate Assessment";
        btn.disabled = false;
    }
});
