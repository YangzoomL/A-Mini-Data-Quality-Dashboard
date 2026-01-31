const API = "http://127.0.0.1:8000";

function openTab(tabName) {
    document.querySelectorAll(".tab-content").forEach(el => el.classList.remove("active"));
    document.querySelectorAll(".tab").forEach(el => el.classList.remove("active"));
    document.getElementById(tabName).classList.add("active");
    document.querySelector(`.tab[onclick="openTab('${tabName}')"]`).classList.add("active");
}

// Upload
document.getElementById("uploadForm").addEventListener("submit", async (e) => {
    e.preventDefault();
    const data = new FormData();
    data.append("name", document.getElementById("datasetName").value);
    data.append("file", document.getElementById("csvFile").files[0]);

    try {
        const res = await fetch(`${API}/data_quality`, { method: "POST", body: data });
        const result = await res.json();
        document.getElementById("uploadMessage").textContent = `Uploaded: ${result.name}`;
        e.target.reset();
        loadDatasets();
    } catch (err) {
        document.getElementById("uploadMessage").textContent = "Upload failed!";
        console.error(err);
    }
});

// Load datasets
async function loadDatasets() {
    const list = document.getElementById("datasetList");
    try {
        const res = await fetch(`${API}/data_quality`);
        const data = await res.json();
        list.innerHTML = "";
        data.forEach(d => {
            const li = document.createElement("li");
            li.innerHTML = `<a href="#" onclick="showReport(${d.id})">${d.name}</a>`;
            list.appendChild(li);
        });
    } catch (err) {
        list.innerHTML = "<li>Failed to load datasets</li>";
        console.error(err);
    }
}

// Show report
async function showReport(id) {
    const reportEl = document.getElementById("reportContent");
    try {
        const res = await fetch(`${API}/data_quality/${id}`);
        const data = await res.json();

        // Build HTML table
        let html = `<h3>Missing Values</h3><table border="1"><tr><th>Column</th><th>% Missing</th></tr>`;
        for (const [col, val] of Object.entries(data.missing_values)) {
            html += `<tr><td>${col}</td><td>${val}</td></tr>`;
        }
        html += `</table>`;

        html += `<h3>Duplicate Rows</h3><p>${data.duplicate_rows}</p>`;

        if (data.anomalies.length > 0) {
            html += `<h3>Top Anomalies</h3><table border="1"><tr>`;
            Object.keys(data.anomalies[0]).forEach(col => html += `<th>${col}</th>`);
            html += `</tr>`;
            data.anomalies.forEach(row => {
                html += `<tr>`;
                Object.values(row).forEach(val => html += `<td>${val}</td>`);
                html += `</tr>`;
            });
            html += `</table>`;
        }

        reportEl.innerHTML = html;
        openTab("report");
    } catch (err) {
        reportEl.textContent = "Failed to load report";
        console.error(err);
    }
}

// Initial load
loadDatasets();
