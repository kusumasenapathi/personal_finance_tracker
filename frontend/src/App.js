import { useState, useEffect } from "react";
import { getTransactions } from "./api";
import TransactionForm from "./TransactionForm";
import TransactionList from "./TransactionList";
import "./App.css";

function App() {
  const [transactions, setTransactions] = useState([]);

  const loadTransactions = async () => {
    const data = await getTransactions();
    setTransactions(data);
  };

  useEffect(() => {
    loadTransactions();
  }, []);

  return (
    <div>
      <h1>Personal Finance Tracker</h1>
      <TransactionForm onAdd={loadTransactions} />
      <TransactionList transactions={transactions} />
    </div>
  );
}

export default App;
