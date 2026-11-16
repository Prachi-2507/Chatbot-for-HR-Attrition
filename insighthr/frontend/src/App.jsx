import { useEffect, useRef, useState } from "react";

const API_URL = import.meta.env.VITE_API_URL || "http://localhost:8000";

const SUGGESTIONS = [
  "How many days of annual leave do I get?",
  "Can I work from home?",
  "What is the notice period for resignation?",
];

export default function App() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);
  const endRef = useRef(null);

  useEffect(() => {
    endRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages, loading]);

  async function send(text) {
    const question = text.trim();
    if (!question || loading) return;

    setMessages((m) => [...m, { role: "user", text: question }]);
    setInput("");
    setLoading(true);

    try {
      const res = await fetch(`${API_URL}/chat`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ question }),
      });
      const data = await res.json();
      if (!res.ok) throw new Error(data.detail || "Request failed");
      setMessages((m) => [
        ...m,
        { role: "assistant", text: data.answer, sources: data.sources || [] },
      ]);
    } catch (err) {
      setMessages((m) => [
        ...m,
        {
          role: "assistant",
          error: true,
          text: `Could not reach the assistant. ${err.message}. Check that the backend is running on ${API_URL}.`,
        },
      ]);
    } finally {
      setLoading(false);
    }
  }

  function onKeyDown(e) {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      send(input);
    }
  }

  return (
    <div className="app">
      <header className="top">
        <h1>InsightHR</h1>
        <p>Ask about leave, work from home, conduct and reimbursements. Answers come from your HR policy documents.</p>
      </header>

      <main className="thread" aria-live="polite">
        {messages.length === 0 && (
          <div className="empty">
            <p>Try a question:</p>
            <div className="chips">
              {SUGGESTIONS.map((s) => (
                <button key={s} className="chip" onClick={() => send(s)}>
                  {s}
                </button>
              ))}
            </div>
          </div>
        )}

        {messages.map((m, i) => (
          <div key={i} className={`msg ${m.role}${m.error ? " error" : ""}`}>
            <div className="bubble">{m.text}</div>
            {m.sources?.length > 0 && (
              <div className="sources">
                <span>From</span>
                {m.sources.map((s) => (
                  <code key={s}>{s}</code>
                ))}
              </div>
            )}
          </div>
        ))}

        {loading && (
          <div className="msg assistant">
            <div className="bubble typing">Searching policies…</div>
          </div>
        )}
        <div ref={endRef} />
      </main>

      <div className="composer">
        <textarea
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={onKeyDown}
          placeholder="Ask an HR question"
          rows={1}
          aria-label="Your question"
        />
        <button onClick={() => send(input)} disabled={loading || !input.trim()}>
          Send
        </button>
      </div>
    </div>
  );
}
