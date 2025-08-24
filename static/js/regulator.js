async function fetchBatches() {
  try {
    const response = await fetch("/api/get_all_batches");
    if (!response.ok) throw new Error(await response.text());
    const batches = await response.json();
    populateBatchTable(batches);
  } catch (err) {
    updateOutput("output", {error: err.message});
  }
}

function populateBatchTable(batches) {
  const tbody = document.getElementById("batchTableBody");
  tbody.innerHTML = "";
  for (const batchNo in batches) {
    const batch = batches[batchNo];
    const tr = document.createElement("tr");
    tr.innerHTML = `
      <td>${batchNo}</td>
      <td>${batch.productName}</td>
      <td>${batch.expiryDate}</td>
      <td>${batch.owner}</td>
      <td>${batch.recalled ? "Yes" : "No"}</td>
      <td><button class="btn btn-danger btn-sm" ${batch.recalled ? "disabled" : ""} onclick="recallBatch('${batchNo}')">Recall</button></td>
    `;
    tbody.appendChild(tr);
  }
}

async function recallBatch(batchNo) {
  try {
    const result = await postJSON("/api/recall", {batchNo});
    updateOutput("output", result);
    fetchBatches();
  } catch (err) {
    updateOutput("output", {error: err.message});
  }
}

document.addEventListener("DOMContentLoaded", fetchBatches);
