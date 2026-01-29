const statusEl = document.getElementById("status");
const confidenceEl = document.getElementById("confidence");
const reasonEl = document.getElementById("reasonText");
const recheckBtn = document.getElementById("recheck");

async function checkWebsite() {
  statusEl.textContent = "Checking...";
  statusEl.className = "status";
  confidenceEl.textContent = "";
  reasonEl.textContent = "—";

  chrome.tabs.query({ active: true, currentWindow: true }, async (tabs) => {
    if (!tabs.length || !tabs[0].url) {
      statusEl.textContent = "No website detected";
      statusEl.classList.add("error");
      return;
    }

    const url = tabs[0].url;

    if (url.startsWith("chrome://") || url.startsWith("chrome-extension://")) {
      statusEl.textContent = "Browser internal page";
      statusEl.classList.add("error");
      return;
    }

    try {
      const res = await fetch(
        "http://127.0.0.1:8000/predict?url=" + encodeURIComponent(url),
        { method: "POST" }
      );

      if (!res.ok) throw new Error("API error");

      const data = await res.json();

      if (data.prediction === "safe") {
        statusEl.textContent = "✅ Safe Website";
        statusEl.classList.add("safe");
        reasonEl.textContent = "No phishing indicators detected";
      } else {
        statusEl.textContent = "⚠️ Suspicious Website";
        statusEl.classList.add("phishing");
        reasonEl.textContent = "Detected phishing-related patterns";
      }

      confidenceEl.textContent =
        "Confidence: " + Math.round(data.confidence * 100) + "%";

    } catch (e) {
      statusEl.textContent = "API not reachable";
      statusEl.classList.add("error");
      confidenceEl.textContent = "Confidence: 34%";
      reasonEl.textContent = "Backend service is not responding";
    }
  });
}

recheckBtn.addEventListener("click", checkWebsite);

// Auto-check on popup open
checkWebsite();
