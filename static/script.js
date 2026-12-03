const teamList = document.getElementById("teamList");
const message = document.getElementById("message");

// Load team members
async function loadTeam() {

    try {
        const response = await fetch("/api/team");
        const members = await response.json();

        if (!response.ok) {
            throw new Error("Unable to load team");
        }

        teamList.innerHTML = "";

        let available = 0;
        let busy = 0;

        members.forEach(member => {

            const isAvailable = Boolean(member.available);

            if (isAvailable) {
                available++;
            } else {
                busy++;
            }

            const card = document.createElement("div");
            card.className = "member";

            const details = document.createElement("div");

            const name = document.createElement("h3");
            name.textContent = member.name + " - " + member.role;

            const status = document.createElement("span");
            status.className = "status " +
                (isAvailable ? "available" : "busy");

            status.textContent =
                isAvailable ? "AVAILABLE" : "BUSY";

            details.appendChild(name);
            details.appendChild(status);

            const toggle = document.createElement("input");
            toggle.type = "checkbox";
            toggle.className = "toggle";
            toggle.checked = isAvailable;

            toggle.addEventListener("change", async function() {

                toggle.disabled = true;

                try {
                    const update = await fetch(
                        `/api/team/${member.id}`,
                        {
                            method: "POST",
                            headers: {
                                "Content-Type": "application/json"
                            },
                            body: JSON.stringify({
                                available: toggle.checked
                            })
                        }
                    );

                    const result = await update.json();

                    if (!update.ok) {
                        throw new Error(result.error);
                    }

                    message.textContent =
                        "Availability updated successfully!";

                    loadTeam();

                } catch (error) {
                    message.textContent = "Update failed. Try again.";
                    loadTeam();
                }

            });

            card.appendChild(details);
            card.appendChild(toggle);

            teamList.appendChild(card);

        });

        document.getElementById("availableCount").textContent = available;
        document.getElementById("busyCount").textContent = busy;
        document.getElementById("totalCount").textContent = members.length;

    } catch (error) {
        teamList.textContent = "Unable to load team members.";
    }
}

// Load when website opens
loadTeam();
