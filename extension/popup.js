const API_URL = "http://127.0.0.1:5000/predict";

chrome.tabs.query({ active: true, currentWindow: true }, async (tabs) => {
  const url = tabs[0].url;
  document.getElementById("url-display").textContent = url;

  try {
    const response = await fetch(API_URL, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ url })
    });

    const data = await response.json();

    document.getElementById("loading-text").style.display = "none";

    const verdictBox = document.getElementById("verdict-box");
    verdictBox.style.display = "block";

    if (data.verdict === "phishing") {
      verdictBox.textContent = "PHISHING DETECTED";
      verdictBox.className = "phishing";
    } else {
      verdictBox.textContent = "SAFE";
      verdictBox.className = "safe";
    }

    document.getElementById("score").style.display = "block";
    document.getElementById("score").textContent = 
      `Confidence score: ${(data.score * 100).toFixed(1)}%`;

    const featuresList = document.getElementById("features-list");
    data.top_features.forEach(f => {
      const row = document.createElement("div");
      row.className = "feature-row";
      row.innerHTML = `
        <span class="feature-name">${f.feature.replace(/_/g, " ")}</span>
        <span class="feature-val">${f.value}</span>
      `;
      featuresList.appendChild(row);
    });

    document.getElementById("features-box").style.display = "block";

  } catch (err) {
    document.getElementById("loading-text").textContent = 
      "Error: Could not connect to API. Make sure Flask is running.";
  }
});