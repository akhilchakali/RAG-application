
import { useState } from "react";
import { askQuestion } from "../services/api";

function ChatWindow() {

  const [question, setQuestion] = useState("");
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);

  const handleAsk = async () => {

    if (!question.trim()) return;

    const currentQuestion = question;

    setMessages((prev) => [
      ...prev,
      {
        type: "user",
        text: currentQuestion
      }
    ]);

    setQuestion("");
    setLoading(true);

    try {

      const result = await askQuestion(currentQuestion);

      setMessages((prev) => [
        ...prev,
        {
          type: "assistant",
          text: result.answer,
          sources: result.sources
        }
      ]);

    } catch (error) {

      setMessages((prev) => [
        ...prev,
        {
          type: "assistant",
          text: `Error: ${error.message}`,
          sources: []
        }
      ]);

    } finally {

      setLoading(false);

    }
  };

  return (
    <div className="chat-section">

      <h3>Ask Your Documents</h3>

      <div className="chat-messages">

        {messages.map((message, index) => (

          <div
            key={index}
            className={`message ${message.type}`}
          >

            <strong>
              {message.type === "user" ? "You" : "AI"}
            </strong>

            <p>{message.text}</p>

            {message.sources?.length > 0 && (
              <div className="sources">

                <strong>Sources:</strong>

                {message.sources.map((source, i) => (
                  <p key={i}>
                    {source.document} - Page {source.page}
                  </p>
                ))}

              </div>
            )}

          </div>

        ))}

      </div>

      <div className="chat-input">

        <input
          type="text"
          value={question}
          placeholder="Ask something about your PDF..."
          onChange={(e) => setQuestion(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === "Enter" && !loading) {
              handleAsk();
            }
          }}
        />

        <button
          onClick={handleAsk}
          disabled={loading}
        >
          {loading ? "Thinking..." : "Ask"}
        </button>

      </div>

    </div>
  );
}

export default ChatWindow;
