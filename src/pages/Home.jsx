import ChatBox from "../components/chatBox";
import ChatInput from "../components/chatInput";
import ArcReactor from "../components/ArcReactor";
import useChat from "../hooks/usechat";
import { LANGUAGE_OPTIONS } from "../constants/languages";
import { useState } from "react";

function Home() {
  const [selectedLanguage, setSelectedLanguage] = useState(LANGUAGE_OPTIONS[0]);
  const { messages, loading, sendMessage } = useChat();

  const handleSendMessage = (text) => {
    sendMessage(text, selectedLanguage);
  };

  return (
    <main className="search-page">
      <section className="search-shell">
        <ArcReactor selectedLanguage={selectedLanguage} loading={loading} />
        <ChatInput
          onSend={handleSendMessage}
          selectedLanguage={selectedLanguage}
          languages={LANGUAGE_OPTIONS}
          onLanguageChange={setSelectedLanguage}
        />
        <ChatBox messages={messages} loading={loading} />
      </section>
    </main>
  );
}

export default Home;
