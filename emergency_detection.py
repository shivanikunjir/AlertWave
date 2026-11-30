
import json
import pickle
import pyaudio
import re
from vosk import Model, KaldiRecognizer

# Load Vosk speech recognition model
speech_model = Model("vosk-model-temp")

# Load trained emergency classification model
with open("models/emergency_model.pkl", "rb") as file:
    classifier = pickle.load(file)

# Function to classify recognized speech
def detect_emergency(text):

    # Clean the recognized text
    text = text.lower()
    text = re.sub(r"[^a-zA-Z0-9\s]", "", text)
    text = re.sub(r"\s+", " ", text).strip()

    if not text:
        return

    # Predict emergency category
    prediction = classifier.predict([text])[0]

    print("Recognized Speech:", text)
    print("Predicted Category:", prediction)

    # Generate terminal alert
    if prediction != "NORMAL":
        print("!!! ALERT: Emergency detected !!!")
    else:
        print("No emergency detected.")

    print("-----------------------------------")


# Initialize microphone
audio = pyaudio.PyAudio()

stream = audio.open(
    format=pyaudio.paInt16,
    channels=1,
    rate=16000,
    input=True,
    frames_per_buffer=8000
)

# Initialize speech recognizer
recognizer = KaldiRecognizer(speech_model, 16000)

print("===== SPEECH-BASED EMERGENCY DETECTION =====")
print("Speak something... Press Ctrl+C to stop.")

try:
    while True:
        data = stream.read(4000, exception_on_overflow=False)

        if recognizer.AcceptWaveform(data):
            result = json.loads(recognizer.Result())
            text = result.get("text", "")

            if text:
                detect_emergency(text)

except KeyboardInterrupt:
    print("\nEmergency detection stopped.")

finally:
    stream.stop_stream()
    stream.close()
    audio.terminate()
