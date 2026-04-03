import { useState } from "react";

function ChatInput({ onSend, selectedLanguage, languages, onLanguageChange }) {
  const [input, setInput] = useState("");

  const handleSubmit = (e) => {
    e.preventDefault();
    if (!input.trim()) return;
    onSend(input);
    setInput("");
  };

  return (
    <form onSubmit={handleSubmit} className="search-form">
      <span className="search-icon" aria-hidden="true">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
          <circle cx="11" cy="11" r="7" />
          <path d="M20 20L16.65 16.65" />
        </svg>
      </span>

      <input
        type="text"
        value={input}
        placeholder="Ask Iron Man AI in English"
        onChange={(e) => setInput(e.target.value)}
        className="search-input"
      />

      <select
        value={selectedLanguage.id}
        onChange={(e) => onLanguageChange(languages.find((language) => language.id === e.target.value))}
        className="language-select"
        aria-label="Reply language"
      >
        {languages.map((language) => (
          <option key={language.id} value={language.id}>
            {language.label}
          </option>
        ))}
      </select>

      <button type="submit" className="send-button">
        Send
      </button>
    </form>
  );
}

export default ChatInput;
