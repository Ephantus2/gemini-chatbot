import { useState } from "react";
import { sendMessage } from "../api/chat";

export default function Chat() {
  const [message, setMessage] = useState("");
  const [messages, setMessages] = useState<string[]>([]);

  const handleSend = async () => {
    if (!message) return;

    const userMessage = message;

    setMessages((prev) => [...prev, "You: " + userMessage]);
    setMessage("");

    const reply = await sendMessage(userMessage);

    setMessages((prev) => [...prev, "AI: " + reply]);
  };

  return (
    <div>
      <h2>AI Chat</h2>

      <div>
        {messages.map((msg, i) => (
          <p key={i}>{msg}</p>
        ))}
      </div>

      <input
        value={message}
        onChange={(e) => setMessage(e.target.value)}
      />

      <button onClick={handleSend}>Send</button>
    </div>
  );
}