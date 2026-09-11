// Change this if your backend runs on a different host/port
const API_URL = "http://127.0.0.1:5000/api/predict";

const chatWindow = document.getElementById("chat-window");
const chatForm = document.getElementById("chat-form");
const userInput = document.getElementById("user-input");
const sendBtn = document.getElementById("send-btn");

function addMessage(html, sender = "bot", extraBubbleClass = "") {
  const messageDiv = document.createElement("div");
  messageDiv.className = `message ${sender}`;

  const bubble = document.createElement("div");
  bubble.className = `bubble ${extraBubbleClass}`.trim();
  bubble.innerHTML = html;

  messageDiv.appendChild(bubble);
  chatWindow.appendChild(messageDiv);
  chatWindow.scrollTop = chatWindow.scrollHeight;
}

function addTypingIndicator() {
  const messageDiv = document.createElement("div");
  messageDiv.className = "message bot";
  messageDiv.id = "typing-indicator";
  messageDiv.innerHTML = `<div class="bubble">Analyzing...</div>`;
  chatWindow.appendChild(messageDiv);
  chatWindow.scrollTop = chatWindow.scrollHeight;
}

function removeTypingIndicator() {
  const el = document.getElementById("typing-indicator");
  if (el) el.remove();
}

chatForm.addEventListener("submit", async (e) => {
  e.preventDefault();
  const text = userInput.value.trim();
  if (!text) return;

  addMessage(escapeHtml(text), "user");
  userInput.value = "";
  sendBtn.disabled = true;
  addTypingIndicator();

  try {
    const response = await fetch(API_URL, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text }),
    });

    const data = await response.json();
    removeTypingIndicator();

    if (!response.ok) {
      addMessage(`⚠️ ${data.error || "Something went wrong."}`, "bot");
      return;
    }

    const isReal = data.label === "REAL";
    const icon = isReal ? "✅" : "🚩";
    const flagsHtml = data.flags && data.flags.length
      ? `<div class="flags">Signals noticed: ${data.flags.join(" · ")}</div>`
      : "";

    addMessage(
      `${icon} <strong>${data.label}</strong> — confidence ~${data.confidence}%${flagsHtml}`,
      "bot",
      `result ${isReal ? "real" : "fake"}`
    );
  } catch (err) {
    removeTypingIndicator();
    addMessage(
      "⚠️ Could not reach the backend. Make sure app.py is running on http://127.0.0.1:5000",
      "bot"
    );
    console.error(err);
  } finally {
    sendBtn.disabled = false;
  }
});

function escapeHtml(str) {
  const div = document.createElement("div");
  div.textContent = str;
  return div.innerHTML;
}
