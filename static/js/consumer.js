document.getElementById("verifyForm").addEventListener("submit", async function(e) {
  e.preventDefault();
  const batchCode = document.getElementById("batchCode").value;
  const resultCard = document.getElementById("resultCard");
  resultCard.style.display = "none";
  resultCard.innerHTML = "";

  try {
    const res = await fetch(`/api/verify/${batchCode}`);
    const data = await res.json();

    let html = "";
    switch (data.status) {
      case "Authentic":
        html = `<div class="alert alert-success"><strong>✅ Genuine Medicine</strong><br>
          Product: ${data.productName}<br>
          Expiry Date: ${data.expiryDate}<br>
          Owner: ${data.owner}</div>`;
        break;
      case "Fake":
        html = `<div class="alert alert-danger"><strong>❌ Fake Medicine!</strong></div>`;
        break;
      case "Recalled":
        html = `<div class="alert alert-warning"><strong>⚠️ Recalled Medicine!</strong> Do not use!</div>`;
        break;
      case "Expired":
        html = `<div class="alert alert-warning"><strong>⏳ Expired Medicine!</strong> Check expiry date before use.</div>`;
        break;
      default:
        html = `<div class="alert alert-info">Unknown status</div>`;
    }
    resultCard.innerHTML = html;
    resultCard.style.display = "block";
  } catch (err) {
    resultCard.innerHTML = `<div class="alert alert-danger">Error: ${err.message}</div>`;
    resultCard.style.display = "block";
  }
});
