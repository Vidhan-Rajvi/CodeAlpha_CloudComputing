/* =============================================
   CodeAlpha AI Chatbot
   ============================================= */

// ---------- State ----------
let ttsEnabled = true;
let isListening = false;
let isDarkMode = false;
let messageCount = 0;
let chatHistory = []; // in-memory JSON export buffer

// ---------- Init ----------
document.addEventListener("DOMContentLoaded", () => {
  document.getElementById("welcome-time").textContent = formatTime(new Date());

  const input = document.getElementById("user-input");

  // Auto-resize textarea
  input.addEventListener("input", () => {
    input.style.height = "auto";
    input.style.height = Math.min(input.scrollHeight, 120) + "px";
    document.getElementById("char-count").textContent =
      `${input.value.length} / 2000`;
  });

  // Enter to send (Shift+Enter = newline)
  input.addEventListener("keydown", (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      sendMessage();
    }
  });
});

// ---------- Send Message ----------
async function sendMessage() {
  const input = document.getElementById("user-input");
  const message = input.value.trim();
  if (!message) return;

  hideSuggestions();
  appendUserMessage(message);
  input.value = "";
  input.style.height = "auto";
  document.getElementById("char-count").textContent = "0 / 2000";
  document.getElementById("send-btn").disabled = true;

  const typingId = showTyping();

  try {
    const res = await fetch("/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message })
    });

    if (!res.ok) throw new Error("Server error");

    const data = await res.json();
    removeTyping(typingId);
    appendBotMessage(data.response, data.id);

    chatHistory.push({
      role: "user",
      content: message,
      time: formatTime(new Date())
    });
    chatHistory.push({
      role: "bot",
      content: data.response,
      time: formatTime(new Date())
    });

    if (ttsEnabled) speakText(data.response);

  } catch (err) {
    removeTyping(typingId);
    appendBotMessage("⚠️ Something went wrong. Please check your connection and try again.");
    console.error(err);
  }

  document.getElementById("send-btn").disabled = false;
  document.getElementById("user-input").focus();
}

// ---------- Append Messages ----------
function appendUserMessage(text) {
  const chatBox = document.getElementById("chat-box");
  const time = formatTime(new Date());
  const div = document.createElement("div");
  div.className = "message-row user-row";
  div.innerHTML = `
    <div class="message user-message">
      <div class="message-content">${escapeHtml(text)}</div>
      <div class="message-meta">
        <span class="msg-time">${time}</span>
      </div>
    </div>
  `;
  chatBox.appendChild(div);
  scrollBottom();
}

function appendBotMessage(text, id = null) {
  const chatBox = document.getElementById("chat-box");
  const time = formatTime(new Date());
  const div = document.createElement("div");
  div.className = "message-row bot-row";
  if (id) {
    div.setAttribute("data-id", id);
  }
  div.innerHTML = `
    <div class="bot-avatar-xs"><span>😳</span></div>
    <div class="message bot-message">
      <div class="message-content">${formatMarkdown(text)}</div>
      <div class="message-meta">
        <span class="msg-time">${time}</span>
        ${id ? `<i class="fas fa-trash delete-btn" style="cursor:pointer; margin-left:10px; color:#ff4d4d;" onclick="deleteHistoryEntry('${id}', this)" title="Delete Message"></i>` : ''}
      </div>
    </div>
  `;
  chatBox.appendChild(div);
  scrollBottom();
}

// ---------- Typing Indicator ----------
function showTyping() {
  const id = "typing-" + Date.now();
  const chatBox = document.getElementById("chat-box");
  const div = document.createElement("div");
  div.className = "typing-row";
  div.id = id;
  div.innerHTML = `
    <div class="bot-avatar-xs"><span>😳</span></div>
    <div class="typing-bubble">
      <div class="typing-dots">
        <span></span><span></span><span></span>
      </div>
    </div>
  `;
  chatBox.appendChild(div);
  scrollBottom();
  return id;
}
function removeTyping(id) {
  const el = document.getElementById(id);
  if (el) el.remove();
}

// ---------- Voice Input ----------
function startVoiceInput() {
  const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
  if (!SpeechRecognition) {
    showToast("Voice input not supported in this browser.");
    return;
  }

  const voiceBtn = document.getElementById("voice-btn");

  if (isListening) {
    recognition && recognition.stop();
    return;
  }

  const recognition = new SpeechRecognition();
  recognition.lang = "en-US";
  recognition.interimResults = false;
  recognition.maxAlternatives = 1;

  recognition.onstart = () => {
    isListening = true;
    voiceBtn.classList.add("voice-active");
    voiceBtn.innerHTML = '<i class="fas fa-microphone-slash"></i>';
    showToast("🎤 Listening...");
  };

  recognition.onresult = (event) => {
    const transcript = event.results[0][0].transcript;
    document.getElementById("user-input").value = transcript;
    document.getElementById("char-count").textContent = `${transcript.length} / 2000`;
  };

  recognition.onend = () => {
    isListening = false;
    voiceBtn.classList.remove("voice-active");
    voiceBtn.innerHTML = '<i class="fas fa-microphone"></i>';
  };

  recognition.onerror = (e) => {
    showToast("Voice error: " + e.error);
    isListening = false;
    voiceBtn.classList.remove("voice-active");
    voiceBtn.innerHTML = '<i class="fas fa-microphone"></i>';
  };

  recognition.start();
}

// ---------- Text-To-Speech ----------
function speakText(text) {
  if (!ttsEnabled) return;
  if (!window.speechSynthesis) return;
  window.speechSynthesis.cancel();
  const utterance = new SpeechSynthesisUtterance(
    text.replace(/<[^>]+>/g, "").substring(0, 500)
  );
  utterance.rate = 1;
  utterance.pitch = 1;
  utterance.volume = 1;
  window.speechSynthesis.speak(utterance);
}

function toggleTTS() {
  ttsEnabled = !ttsEnabled;
  document.getElementById("tts-icon").className =
    ttsEnabled ? "fas fa-volume-up" : "fas fa-volume-mute";
  document.getElementById("tts-label").textContent =
    ttsEnabled ? "TTS: On" : "TTS: Off";
  showToast(ttsEnabled ? "🔊 Text-to-speech enabled" : "🔇 Text-to-speech disabled");
}

function stopAudio() {
  if (window.speechSynthesis) {
    window.speechSynthesis.cancel();
    showToast("🔇 Audio stopped");
  }
}

// ---------- Theme Toggle ----------
function toggleTheme() {
  isDarkMode = !isDarkMode;
  document.documentElement.setAttribute("data-theme", isDarkMode ? "dark" : "light");
  const icon = isDarkMode ? "fas fa-sun" : "fas fa-moon";
  const label = isDarkMode ? "Light Mode" : "Dark Mode";
  document.getElementById("theme-icon").className = icon;
  document.getElementById("theme-label").textContent = label;
  document.getElementById("nav-theme-icon").className = icon;
  showToast(isDarkMode ? "🌙 Dark mode on" : "☀️ Light mode on");
}

// ---------- Clear Chat ----------
async function clearChat() {
  try {
    await fetch("/clear");
    document.getElementById("chat-box").innerHTML = `
      <div class="message-row bot-row">
        <div class="bot-avatar-xs"><span>😳</span></div>
        <div class="message bot-message">
          <div class="message-content">👋 Chat cleared! I am here to assist you with anything you need. Let's create something truly amazing together! ✨</div>
          <div class="message-meta"><span class="msg-time">${formatTime(new Date())}</span></div>
        </div>
      </div>
    `;
    chatHistory = [];
    showSuggestions();
    showToast("🗑️ Chat cleared");
  } catch (e) {
    showToast("Failed to clear chat.");
  }
}

// ---------- Export Chat ----------
function exportChat(format = "txt") {
  if (format === "json") {
    const blob = new Blob([JSON.stringify(chatHistory, null, 2)], { type: "application/json" });
    downloadBlob(blob, "codealpha_chat.json");
  } else {
    const content = chatHistory
      .map(m => `[${m.time}] ${m.role === "user" ? "You" : "AI"}: ${m.content}`)
      .join("\n\n");
    const blob = new Blob([content || "No messages yet."], { type: "text/plain" });
    downloadBlob(blob, "codealpha_chat.txt");
  }
  showToast("📥 Chat exported!");
}

function downloadBlob(blob, filename) {
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = filename;
  a.click();
  URL.revokeObjectURL(a.href);
}

// ---------- Load History from Server ----------
async function loadHistory() {
  try {
    const res = await fetch("/history");
    const data = await res.json();
    if (!data.length) { showToast("No history found."); return; }
    const chatBox = document.getElementById("chat-box");
    chatBox.innerHTML = "";
    data.forEach(entry => {
      appendUserMessage(entry.user);
      appendBotMessage(entry.bot, entry.id);
    });
    showToast(`📂 Loaded ${data.length} messages`);
    toggleSidebar();
  } catch (e) {
    showToast("Failed to load history.");
  }
}

// ---------- Delete Single History Entry ----------
async function deleteHistoryEntry(id, btnElement) {
  if (!confirm("Are you sure you want to delete this message?")) return;
  try {
    const res = await fetch(`/history/${id}`, { method: "DELETE" });
    if (res.ok) {
      const botRow = btnElement.closest(".bot-row");
      if (botRow) {
        const userRow = botRow.previousElementSibling;
        if (userRow && userRow.classList.contains("user-row")) {
          userRow.remove();
        }
        botRow.remove();
      }
      showToast("🗑️ Message deleted");
    } else {
      showToast("Failed to delete message");
    }
  } catch (e) {
    showToast("Error deleting message");
  }
}

// ---------- Sidebar ----------
function toggleSidebar() {
  document.getElementById("sidebar").classList.toggle("open");
  document.getElementById("overlay").classList.toggle("show");
}

// ---------- Suggestions ----------
function sendSuggestion(btn) {
  document.getElementById("user-input").value = btn.textContent;
  hideSuggestions();
  sendMessage();
}
function hideSuggestions() {
  const bar = document.getElementById("suggestions-bar");
  if (bar) bar.style.display = "none";
}
function showSuggestions() {
  const bar = document.getElementById("suggestions-bar");
  if (bar) bar.style.display = "flex";
}

// ---------- Helpers ----------
function scrollBottom() {
  const chatBox = document.getElementById("chat-box");
  chatBox.scrollTop = chatBox.scrollHeight;
}

function formatTime(date) {
  return date.toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" });
}

function escapeHtml(text) {
  return text
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function formatMarkdown(text) {
  return text
    .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
    .replace(/```([\s\S]*?)```/g, "<pre><code>$1</code></pre>")
    .replace(/`([^`]+)`/g, "<code>$1</code>")
    .replace(/\*\*(.*?)\*\*/g, "<strong>$1</strong>")
    .replace(/\*(.*?)\*/g, "<em>$1</em>")
    .replace(/\n/g, "<br/>");
}

function showToast(msg) {
  const toast = document.getElementById("toast");
  toast.textContent = msg;
  toast.style.display = "block";
  clearTimeout(toast._timer);
  toast._timer = setTimeout(() => { toast.style.display = "none"; }, 2800);
}
