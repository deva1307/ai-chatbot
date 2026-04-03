import { useState } from "react";
import { sendChatMessage } from "../services/chatservice";
import { speakText } from "../services/audioservice";

const LANGUAGE_RULES = {
  English: "Reply only in English.",
  Tamil: "Reply only in Tamil script. Do not use English words unless absolutely necessary.",
  Malayalam: "Reply only in Malayalam script. Do not use English words unless absolutely necessary.",
  Telugu: "Reply only in Telugu script. Do not use English words unless absolutely necessary.",
  Hindi: "Reply only in Hindi script. Do not use English words unless absolutely necessary.",
};

const FRIENDLY_ERROR_MESSAGES = {
  English: "AI service is not available right now. Please try again in a moment.",
  Tamil: "AI \u0b9a\u0bc7\u0bb5\u0bc8 \u0ba4\u0bb1\u0bcd\u0baa\u0bcb\u0ba4\u0bc1 \u0b95\u0bbf\u0b9f\u0bc8\u0b95\u0bcd\u0b95\u0bb5\u0bbf\u0bb2\u0bcd\u0bb2\u0bc8. \u0b9a\u0bbf\u0bb1\u0bbf\u0ba4\u0bc1 \u0ba8\u0bc7\u0bb0\u0bae\u0bcd \u0b95\u0bb4\u0bbf\u0ba4\u0bcd\u0ba4\u0bc1 \u0bae\u0bc0\u0ba3\u0bcd\u0b9f\u0bc1\u0bae\u0bcd \u0bae\u0bc1\u0baf\u0bb1\u0bcd\u0b9a\u0bbf\u0b95\u0bcd\u0b95\u0bb5\u0bc1\u0bae\u0bcd.",
  Malayalam: "AI \u0d38\u0d47\u0d35\u0d28\u0d02 \u0d07\u0d2a\u0d4d\u0d2a\u0d4b\u0d33\u0d4d\u200d \u0d32\u0d2d\u0d4d\u0d2f\u0d2e\u0d32\u0d4d\u0d32. \u0d15\u0d41\u0d31\u0d1a\u0d4d\u0d1a\u0d41 \u0d38\u0d2e\u0d2f\u0d02 \u0d15\u0d34\u0d3f\u0d1e\u0d4d\u0d1e\u0d4d \u0d35\u0d40\u0d23\u0d4d\u0d1f\u0d41\u0d02 \u0d36\u0d4d\u0d30\u0d2e\u0d3f\u0d15\u0d4d\u0d15\u0d41\u0d15.",
  Telugu: "AI \u0c38\u0c47\u0c35 \u0c2a\u0c4d\u0c30\u0c38\u0c4d\u0c24\u0c41\u0c24\u0c02 \u0c05\u0c02\u0c26\u0c41\u0c2c\u0c3e\u0c1f\u0c41\u0c32\u0c4b \u0c32\u0c47\u0c26\u0c41. \u0c15\u0c4a\u0c26\u0c4d\u0c26\u0c3f\u0c38\u0c47\u0c2a\u0c1f\u0c3f \u0c24\u0c30\u0c4d\u0c35\u0c3e\u0c24 \u0c2e\u0c33\u0c4d\u0c33\u0c40 \u0c2a\u0c4d\u0c30\u0c2f\u0c24\u0c4d\u0c28\u0c3f\u0c02\u0c1a\u0c02\u0c21\u0c3f.",
  Hindi: "AI \u0938\u0947\u0935\u093e \u0905\u092d\u0940 \u0909\u092a\u0932\u092c\u094d\u0927 \u0928\u0939\u0940\u0902 \u0939\u0948\u0964 \u0915\u0943\u092a\u092f\u093e \u0925\u094b\u095c\u0940 \u0926\u0947\u0930 \u092c\u093e\u0926 \u092b\u093f\u0930 \u0938\u0947 \u0915\u094b\u0936\u093f\u0936 \u0915\u0930\u0947\u0902\u0964",
};

const buildLanguagePrompt = (text, languageLabel) => {
  const languageRule = LANGUAGE_RULES[languageLabel] || `Reply only in ${languageLabel}.`;

  return [
    "You are a multilingual assistant.",
    `The user's message is in English: \"${text}\".`,
    "Understand the English input correctly before answering.",
    languageRule,
    `The selected response language is ${languageLabel}.`,
    "Return the final answer in one language only.",
    "Do not include translation notes, bilingual output, or English explanation unless the user asks for it.",
    "Keep the answer clear, natural, and helpful.",
  ].join(" ");
};

const getFriendlyErrorMessage = (error, languageLabel) => {
  const fallback = FRIENDLY_ERROR_MESSAGES[languageLabel] || FRIENDLY_ERROR_MESSAGES.English;

  if (!(error instanceof Error)) {
    return fallback;
  }

  const technicalPatterns = [
    "Could not connect to LM Studio",
    "LM Studio returned an error",
    "Request to LM Studio failed",
    "Backend is unreachable",
    "Unable to get AI reply right now",
  ];

  if (technicalPatterns.some((pattern) => error.message.includes(pattern))) {
    return fallback;
  }

  return error.message;
};

const useChat = () => {
  const [messages, setMessages] = useState([
    {
      role: "assistant",
      content: "Type in English. I will reply in the language you select with both text and voice.",
      language: "English",
    },
  ]);
  const [loading, setLoading] = useState(false);

  const sendMessage = async (text, language) => {
    if (!text.trim()) return;

    const userMessage = {
      role: "user",
      content: text,
      language: "English",
    };
    const updatedMessages = [...messages, userMessage];
    setMessages(updatedMessages);
    setLoading(true);

    try {
      const history = updatedMessages.map((msg) => ({
        role: msg.role,
        content: msg.content,
      }));

      const prompt = buildLanguagePrompt(text, language.label);
      const data = await sendChatMessage(prompt, history);
      const aiMessage = {
        role: "assistant",
        content: data.reply,
        language: language.label,
      };

      setMessages((prev) => [...prev, aiMessage]);
      speakText(data.reply, language.speechCode);
    } catch (error) {
      const errorMessage = getFriendlyErrorMessage(error, language.label);

      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content: errorMessage,
          language: language.label,
        },
      ]);
    } finally {
      setLoading(false);
    }
  };

  return {
    messages,
    loading,
    sendMessage,
  };
};

export default useChat;
