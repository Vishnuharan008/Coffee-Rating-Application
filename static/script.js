const message = document.getElementById("message");

async function voteCoffee(id, button) {
    if (button.disabled) return;

    button.disabled = true;
    message.textContent = "Recording your vote...";

    try {
        const response = await fetch(`/vote/${id}`, {
            method: "POST"
        });

        const result = await response.json();

        if (!response.ok || !result.success) {
            throw new Error(result.message || "Voting failed");
        }

        const card = document.getElementById(`coffee-${id}`);
        card.querySelector(".vote-count").textContent =
            result.coffee.votes;

        message.textContent =
            `Thank you! Your vote for ${result.coffee.name} was recorded.`;

        updateTotalVotes();

    } catch (error) {
        message.textContent = error.message;
        message.style.color = "#c0392b";
    } finally {
        button.disabled = false;
    }
}

async function updateTotalVotes() {
    try {
        const response = await fetch("/api/coffees");
        const coffees = await response.json();

        const total = coffees.reduce(
            (sum, coffee) => sum + coffee.votes, 0
        );

        document.getElementById("totalVotes").textContent = total;
    } catch (error) {
        console.error("Unable to update vote total:", error);
    }
}

updateTotalVotes();
