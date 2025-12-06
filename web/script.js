const chat = document.getElementById("chat");
const input = document.getElementById("input");
const sendBtn = document.getElementById("sendBtn");

// Add message to chat box
function addMessage(text, sender) {
  const div = document.createElement("div");
  div.className = sender === "user" ? "msg-user" : "msg-kanha";

  const bubble = document.createElement("span");
  bubble.className = "bubble";
  bubble.innerHTML = text.replace(/\n/g, "<br>");

  div.appendChild(bubble);
  chat.appendChild(div);
  chat.scrollTop = chat.scrollHeight;
}

sendBtn.addEventListener("click", async () => {
  const message = input.value.trim();
  if (!message) return;

  addMessage(message, "user");
  input.value = "";

  try {
    const res = await fetch("http://127.0.0.1:5000/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message }),
    });

    const data = await res.json();

    if (data.error) {
      addMessage("Error: " + data.error, "kanha");
    } else {
      addMessage(data.reply, "kanha");
    }
  } catch (e) {
    addMessage("⚠️ Unable to reach Kanha.ai backend.", "kanha");
  }
});

// Send message on Enter key
input.addEventListener("keydown", (e) => {
  if (e.key === "Enter" && !e.shiftKey) {
    e.preventDefault();
    sendBtn.click();
  }
});
