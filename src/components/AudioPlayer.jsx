import { stopSpeaking } from "../services/audioService";

function AudioPlayer() {
  return (
    <button onClick={stopSpeaking} className="control-button" type="button">
      Stop Voice
    </button>
  );
}

export default AudioPlayer;
