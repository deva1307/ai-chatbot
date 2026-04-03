import MessageBubble from "./messagebubble";

function ChatBox({ messages, loading }) {
  return (
    <section className="results-panel shared-card">
      <div className="results-header">
        <div>
          <p className="results-kicker">Conversation</p>
          <h2>Assistant Replies</h2>
        </div>
        {loading && <span className="results-status">Working...</span>}
      </div>

      <div className="messages-list">
        {messages.map((msg, index) => (
          <MessageBubble
            key={index}
            role={msg.role}
            content={msg.content}
            language={msg.language}
          />
        ))}
      </div>
    </section>
  );
}

export default ChatBox;
