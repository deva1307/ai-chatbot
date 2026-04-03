const findBestVoice = (voices, languageCode) => {
  const normalized = languageCode.toLowerCase();
  const languagePrefix = normalized.split("-")[0];

  return (
    voices.find((voice) => voice.lang?.toLowerCase() === normalized) ||
    voices.find((voice) => voice.lang?.toLowerCase().startsWith(normalized)) ||
    voices.find((voice) => voice.lang?.toLowerCase().startsWith(languagePrefix)) ||
    null
  );
};

const createUtterance = (text, languageCode, voices) => {
  const utterance = new SpeechSynthesisUtterance(text);
  utterance.rate = 0.96;
  utterance.pitch = 0.95;
  utterance.volume = 1;
  utterance.lang = languageCode;

  const matchedVoice = findBestVoice(voices, languageCode);
  if (matchedVoice) {
    utterance.voice = matchedVoice;
  }

  return utterance;
};

export const speakText = (text, languageCode = "en-US") => {
  if (!window.speechSynthesis || !text?.trim()) return;

  const synth = window.speechSynthesis;
  synth.cancel();

  const speak = () => {
    const voices = synth.getVoices();
    const utterance = createUtterance(text, languageCode, voices);
    synth.speak(utterance);
  };

  const voices = synth.getVoices();
  if (voices.length > 0) {
    speak();
    return;
  }

  const handleVoicesChanged = () => {
    synth.removeEventListener("voiceschanged", handleVoicesChanged);
    speak();
  };

  synth.addEventListener("voiceschanged", handleVoicesChanged);

  setTimeout(() => {
    synth.removeEventListener("voiceschanged", handleVoicesChanged);
    speak();
  }, 1200);
};

export const stopSpeaking = () => {
  if (window.speechSynthesis) {
    window.speechSynthesis.cancel();
  }
};
