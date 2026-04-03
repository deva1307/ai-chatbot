function MicButton({ isListening, onStart, onStop }) {
  return (
    <button
      onClick={isListening ? onStop : onStart}
      className={`control-button ${isListening ? "control-button-live" : ""}`}
      type="button"
    >
      {isListening ? "Stop Listening" : "Start Listening"}
    </button>
  );
}

export default MicButton;
