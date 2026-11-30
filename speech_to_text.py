import json
import pyaudio
from vosk import Model, KaldiRecognizer

model = Model("vosk-model-temp")

audio = pyaudio.PyAudio()

stream = audio.open(
    format=pyaudio.paInt16,
    channels=1,
    rate=16000,
    input=True,
    frames_per_buffer=8000
)

recognizer = KaldiRecognizer(model, 16000)

print("Speak something... Press Ctrl+C to stop.")

try:
    while True:
        data = stream.read(4000, exception_on_overflow=False)

        if recognizer.AcceptWaveform(data):
            result = json.loads(recognizer.Result())
            text = result.get("text", "")

            if text:
                print("Recognized Speech:", text)

except KeyboardInterrupt:
    print("\nSpeech recognition stopped.")

finally:
    stream.stop_stream()
    stream.close()
    audio.terminate()