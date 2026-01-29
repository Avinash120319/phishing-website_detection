chrome.tabs.onUpdated.addListener(async (tabId, changeInfo, tab) => {
  if (changeInfo.status !== "complete" || !tab.url) return;

  try {
    const response = await fetch(
      "http://127.0.0.1:8000/predict?url=" + encodeURIComponent(tab.url),
      { method: "POST" }
    );

    const data = await response.json();

    if (data.prediction === "phishing" && data.confidence >= 0.8) {
      chrome.tabs.update(tabId, {
        url: chrome.runtime.getURL(
          `warning.html?url=${encodeURIComponent(tab.url)}&confidence=${Math.round(data.confidence * 100)}`
        )
      });
    }

  } catch (e) {
    console.error("API error", e);
  }
});
