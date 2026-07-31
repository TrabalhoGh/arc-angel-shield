import { useEffect, useState } from "react";
import api from "./api";
import RiskChart from "./components/RiskChart";

function App() {
  const [dashboard, setDashboard] = useState(null);

  useEffect(() => {
    async function loadDashboard() {
      try {
        const response = await api.get("/dashboard");
        setDashboard(response.data);
      } catch (error) {
        console.log(error);
      }
    }

    loadDashboard();
  }, []);

  if (!dashboard) {
  return <h2>Loading SOC Dashboard...</h2>;
}

console.log(dashboard);

  return (
    <div style={{ padding: 20 }}>
      <h1>🛡️ Arc Angel Shield - SOC Dashboard</h1>

      <div style={{ display: "flex", gap: 20, marginBottom: 30 }}>
        <div>Total Events: {dashboard.total_events}</div>
        <div>Phishing: {dashboard.phishing}</div>
        <div>Safe: {dashboard.safe}</div>
        <div>Suspicious: {dashboard.suspicious}</div>
      </div>

      <RiskChart data={dashboard} />

      <h3>Risk Ratio: {dashboard.risk_ratio}%</h3>

      <h3>Top Users</h3>

      <ul>
        {dashboard.top_users?.map((user, index) => (
          <li key={index}>
            {user.user} - {user.count} events
          </li>
        ))}
      </ul>
    </div>
  );
}

export default App;