const API_URL = "http://127.0.0.1:5000";

export async function getTransactions() {
  const response = await fetch(`${API_URL}/transactions`);
  return response.json();
}

export async function addTransaction(transaction) {
  const response = await fetch(`${API_URL}/transactions`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(transaction),
  });
  return response.json();
}
