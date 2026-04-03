function MessageBubble({ role, content, language }) {
  const isUser = role === "user";

  return (
    <div className={`message-row ${isUser ? "message-row-user" : "message-row-assistant"}`}>
      <div className={`message-card ${isUser ? "message-card-user" : "message-card-assistant"}`}>
        <div className="message-meta">
          <span>{isUser ? "English Input" : "Reply"}</span>
          {language && <span>{language}</span>}
        </div>
        <p>{content}</p>
      </div>
    </div>
  );
}

export default MessageBubble;
