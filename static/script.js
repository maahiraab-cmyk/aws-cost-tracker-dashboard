// Colors pulled to match style.css tokens
const GOLD = "#39FF8F";
const GOLD_FADE = "rgba(57, 255, 143, 0.12)";
const OFF_WHITE = "#EDEFF4";
const HAIRLINE = "#2A3B5C";

const SERVICE_PALETTE = [
  "#39FF8F", "#E0A83D", "#7C93C9", "#E2685E", "#C990E0", "#5CB8C4", "#D4B36A"
];

Chart.defaults.font.family = "'JetBrains Mono', monospace";
Chart.defaults.color = OFF_WHITE;

const trendEl = document.getElementById("trendChart");
if (trendEl && trendDates.length > 0) {
  new Chart(trendEl, {
    type: "line",
    data: {
      labels: trendDates,
      datasets: [{
        data: trendTotals,
        borderColor: GOLD,
        backgroundColor: GOLD_FADE,
        borderWidth: 2,
        pointRadius: 3,
        pointBackgroundColor: GOLD,
        pointBorderColor: "#0F1729",
        pointBorderWidth: 2,
        fill: true,
        tension: 0.35,
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: { legend: { display: false } },
      scales: {
        x: {
          grid: { color: HAIRLINE, drawTicks: false },
          border: { color: HAIRLINE },
          ticks: { font: { size: 12 }, color: OFF_WHITE }
        },
        y: {
          grid: { color: HAIRLINE, drawTicks: false },
          border: { display: false },
          ticks: {
            font: { size: 12 },
            color: OFF_WHITE,
            callback: (v) => "$" + v
          }
        }
      }
    }
  });
}

const serviceEl = document.getElementById("serviceChart");
if (serviceEl && serviceLabels.length > 0) {
  new Chart(serviceEl, {
    type: "doughnut",
    data: {
      labels: serviceLabels,
      datasets: [{
        data: serviceTotals,
        backgroundColor: SERVICE_PALETTE,
        borderColor: "#18233A",
        borderWidth: 2,
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: {
          position: "bottom",
          labels: {
            font: { size: 12 },
            color: OFF_WHITE,
            boxWidth: 10,
            padding: 10,
          }
        }
      }
    }
  });
}
