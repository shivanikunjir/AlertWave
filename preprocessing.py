
import pandas as pd
import re

# Load dataset
df = pd.read_csv("dataset/emergency_dataset.csv")

# Text cleaning function
def preprocess_text(text):

    # Convert text to lowercase
    text = text.lower()

    # Remove punctuation and special characters
    text = re.sub(r"[^a-z0-9\s]", "", text)

    # Remove extra spaces
    text = re.sub(r"\s+", " ", text).strip()

    return text

# Apply preprocessing
df["cleaned_text"] = df["text"].apply(preprocess_text)

# Tokenization
df["tokens"] = df["cleaned_text"].apply(lambda x: x.split())

# Save processed dataset
df.to_csv("dataset/processed_dataset.csv", index=False)

print("NLP preprocessing completed!")
print("\nOriginal and processed text:")

print(df[["text", "cleaned_text", "tokens"]].head(10))
