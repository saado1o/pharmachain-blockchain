document.getElementById("registerForm").addEventListener("submit", async function (event) {
  event.preventDefault();
  const batchNo = document.getElementById("batchNo").value;
  const productName = document.getElementById("productName").value;
  const expiryDate = document.getElementById("expiryDate").value;

  try {
    const result = await postJSON("/api/register", { batchNo, productName, expiryDate });
    updateOutput("output", result);
    this.reset();
  } catch (error) {
    updateOutput("output", { error: error.message });
  }
});
