import { Pie } from "react-chartjs-2";
import {
  Chart as ChartJS,
  ArcElement,
  Tooltip,
  Legend
} from "chart.js";

ChartJS.register(
  ArcElement,
  Tooltip,
  Legend
);

export default function RiskChart({ data }) {

  const chartData = {
    labels: ["Safe", "Phishing", "Suspicious"],
    datasets: [
      {
        data: [
          data.safe,
          data.phishing,
          data.suspicious
        ],
        backgroundColor: [
          "#2ecc71",
          "#e74c3c",
          "#f1c40f"
        ]
      }
    ]
  };

  return (
    <div style={{ width: "400px" }}>
      <h3>Risk Distribution</h3>
      <Pie data={chartData} />
    </div>
  );
}