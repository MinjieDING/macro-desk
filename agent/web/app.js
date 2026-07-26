const thread = document.getElementById("thread");
const form = document.getElementById("composer");
const input = document.getElementById("input");
const sendBtn = document.getElementById("send");
const saveToggle = document.getElementById("saveToggle");

function addMsg(role, text) {
  const el = document.createElement("article");
  el.className = `msg ${role}`;
  const label = role === "user" ? "你" : "Macro Desk";
  el.innerHTML = `<span class="role">${label}</span>${formatMarkdown(text)}`;
  thread.appendChild(el);
  thread.scrollTop = thread.scrollHeight;
}

function escapeHtml(s) {
  return String(s)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;");
}

function formatMarkdown(md) {
  // lightweight markdown for chat bubbles
  let html = escapeHtml(md);
  html = html.replace(/^### (.*)$/gm, "<h3>$1</h3>");
  html = html.replace(/^## (.*)$/gm, "<h3>$1</h3>");
  html = html.replace(/^# (.*)$/gm, "<h3>$1</h3>");
  html = html.replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>");
  html = html.replace(/`([^`]+)`/g, "<code>$1</code>");
  html = html.replace(/^\- (.*)$/gm, "• $1");
  return html;
}

async function ask(message) {
  addMsg("user", message);
  sendBtn.disabled = true;
  const thinking = document.createElement("article");
  thinking.className = "msg bot";
  thinking.innerHTML = `<span class="role">Macro Desk</span>正在处理…`;
  thread.appendChild(thinking);
  thread.scrollTop = thread.scrollHeight;

  try {
    const res = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message, save: saveToggle.checked }),
    });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const data = await res.json();
    thinking.remove();
    addMsg("bot", data.reply_markdown || JSON.stringify(data, null, 2));
  } catch (err) {
    thinking.remove();
    addMsg("bot", `请求失败：${err.message}\n\n请确认已启动后端：uvicorn app:app --reload --port 8787`);
  } finally {
    sendBtn.disabled = false;
    input.focus();
  }
}

form.addEventListener("submit", (e) => {
  e.preventDefault();
  const msg = input.value.trim();
  if (!msg) return;
  input.value = "";
  ask(msg);
});

document.querySelectorAll(".chips button").forEach((btn) => {
  btn.addEventListener("click", () => ask(btn.dataset.q));
});

addMsg(
  "bot",
  "你好。我是 Macro Desk 的网页入口。\n\n可以直接点上方快捷指令，或输入「今日宏观」「写 CPI 点评」。"
);
input.focus();
