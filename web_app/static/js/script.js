
async function updateParkingStats() {
    try {
        const response = await fetch("/api/stats");

        if (!response.ok) {
            throw new Error("Could not fetch parking statistics");
        }

        const data = await response.json();

        document.getElementById("total").textContent = data.total;
        document.getElementById("free").textContent = data.free;
        document.getElementById("occupied").textContent = data.occupied;
        document.getElementById("occupancy").textContent =
            data.occupancy + "%";

    } catch (error) {
        console.error("Dashboard update error:", error);
    }
}

// Update immediately and then every second
updateParkingStats();
setInterval(updateParkingStats, 1000);
