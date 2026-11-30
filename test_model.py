
import pickle
import re

# Load trained model
with open("models/emergency_model.pkl", "rb") as file:
    model = pickle.load(file)

# Test sentences
test_sentences = [
    "Please help me, I am trapped",
    "There is a fire in the building",
    "I am having chest pain",
    "Someone is following me",
    "I am watching television",
    "Can you help me with my homework?"
]

print("EMERGENCY DETECTION TEST RESULTS")
print("-" * 45)

for sentence in test_sentences:

    # Basic text preprocessing
    cleaned_text = sentence.lower()
    cleaned_text = re.sub(r"[^a-zA-Z\s]", "", cleaned_text)
    cleaned_text = re.sub(r"\s+", " ", cleaned_text).strip()

    # Predict intent
    prediction = model.predict([cleaned_text])[0]

    print("\nSentence:", sentence)
    print("Predicted Intent:", prediction)
