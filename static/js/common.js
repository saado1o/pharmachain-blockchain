async function postJSON(url, data) {
  const res = await fetch(url, {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify(data)
  });
  if (!res.ok) throw new Error(await res.text());
  return await res.json();
}

function updateOutput(id, data) {
  document.getElementById(id).textContent = JSON.stringify(data, null, 2);
}
