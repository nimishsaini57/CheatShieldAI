function startExam() {
  fetch("/start_exam", { method: "POST" });
  document.getElementById("status").innerText = "Exam Status: RUNNING";
}

function stopExam() {
  fetch("/stop_exam", { method: "POST" });
  document.getElementById("status").innerText = "Exam Status: STOPPED";
}

if (window.location.pathname.includes("admin")) {
  setInterval(loadData, 2000);
}

function loadData() {
  fetch("/sessions")
    .then(res => res.json())
    .then(data => {
      const body = document.getElementById("table-body");
      body.innerHTML = "";

      data.forEach(r => {
        const tr = document.createElement("tr");

        if (r.status === "SAFE") tr.className = "safe";
        else if (r.status === "SUSPICIOUS") tr.className = "suspicious";
        else tr.className = "cheating";

        tr.innerHTML = `
          <td>${r.id}</td>
          <td>${r.faces}</td>
          <td>${r.risk_score}</td>
          <td>${r.status}</td>
          <td>${r.timestamp}</td>
        `;
        body.appendChild(tr);
      });
    });
}
