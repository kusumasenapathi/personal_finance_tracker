function TransactionList({ transactions }) {
  return (
    <div>
      <h2>Transactions</h2>
      <ul>
        {transactions.map((t) => (
          <li key={t.id}>
            <strong>{t.type.toUpperCase()}</strong> - {t.category} - ${t.amount} on {t.date} ({t.note})
          </li>
        ))}
      </ul>
    </div>
  );
}

export default TransactionList;
