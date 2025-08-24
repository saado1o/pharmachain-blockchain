document.getElementById("transferForm").addEventListener("submit", async function (e) {
  e.preventDefault();
  const batchNo = document.getElementById("batchNo").value;
  const newOwner = document.getElementById("newOwner").value;

  try {
    const result = await postJSON("/api/transfer", {batchNo, newOwner});
    updateOutput("output", result);
    this.reset();
  } catch (err) {
    updateOutput("output", {error: err.message});
  }
});
