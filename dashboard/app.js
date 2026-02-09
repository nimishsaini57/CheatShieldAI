function loadData() {
    const API_BASE = window.location.origin;

    fetch(`${API_BASE}/sessions`)

        .then(res => res.json())
        .then(data => {
            const body = document.getElementById("table-body");
            body.innerHTML = "";
            if (data.length === 0) {
                body.innerHTML = "<tr><td colspan='5'>No exam data yet</td></tr>";
                return;
}

            data.forEach(row => {
                const tr = document.createElement("tr");
                if (row.status === "SAFE") tr.className = "safe";
                else if (row.status === "SUSPICIOUS") tr.className = "suspicious";
                else tr.className = "cheating";
                tr.innerHTML = `
                    <td>${row.id}</td>
                    <td>${row.faces}</td>
                    <td>${row.risk_score}</td>
                    <td>${row.status}</td>
                    <td>${row.timestamp}</td>
                `;
                body.appendChild(tr);
            });
        });
}

setInterval(loadData, 1000);
loadData();

