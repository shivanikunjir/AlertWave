
import pandas as pd
import os

data = {
    "text": [
        # HELP
        "Please help me",
        "I am trapped inside",
        "Someone please come quickly",
        "Help me I cannot get out",
        "I need immediate help",
        "Please somebody rescue me",
        "I am stuck and cannot move",
        "Can anyone hear me",
        "I am trapped under something",
        "Please send someone to help",
        "I cannot escape from here",
        "Somebody help me now",
        "I need someone to rescue me",
        "Please come and help me",
        "I am lost and need assistance",
        "I am unable to get out",
        "Please respond I need help",
        "I am in trouble",
        "Can somebody help me please",
        "I need urgent assistance",

        # FIRE
        "There is a fire",
        "The building is burning",
        "I can see flames",
        "Fire has started in the kitchen",
        "Smoke is coming from the room",
        "The house is on fire",
        "There is a fire in the building",
        "Flames are spreading quickly",
        "The curtains have caught fire",
        "A fire has started nearby",
        "The office is filled with smoke",
        "Please call the fire department",
        "There is smoke coming from upstairs",
        "The kitchen is burning",
        "A nearby building is on fire",
        "The fire is getting bigger",
        "I smell something burning",
        "The room is filled with smoke",
        "Fire is spreading in the house",
        "We need firefighters immediately",

        # MEDICAL
        "I am having chest pain",
        "I cannot breathe properly",
        "Someone has fainted",
        "I need an ambulance",
        "I am having a heart attack",
        "I am bleeding badly",
        "Someone is unconscious",
        "I have severe chest pain",
        "I am feeling very dizzy",
        "A person has collapsed",
        "I need urgent medical attention",
        "Someone is having a seizure",
        "I cannot stop bleeding",
        "My father is not responding",
        "I am struggling to breathe",
        "Someone needs emergency treatment",
        "I have severe difficulty breathing",
        "A person is seriously injured",
        "Please send medical assistance",
        "Someone has lost consciousness",

        # PERSONAL DANGER
        "Someone is following me",
        "I think someone is watching me",
        "A stranger is trying to break in",
        "Someone is threatening me",
        "I am being attacked",
        "A person is chasing me",
        "Someone is trying to hurt me",
        "I feel unsafe right now",
        "Someone is outside my house",
        "A stranger is following me home",
        "I am being threatened",
        "Someone is trying to enter my room",
        "I am hiding from someone",
        "A person is behaving aggressively",
        "Someone is trying to grab me",
        "I am afraid for my safety",
        "There is an intruder in my house",
        "Someone is threatening my family",
        "I need protection from an attacker",
        "A stranger is trying to harm me",

        # NORMAL
        "I am watching television",
        "Can you help me with my homework",
        "The weather is beautiful today",
        "I am going to college",
        "Please bring me a glass of water",
        "I am reading a book",
        "We are having dinner",
        "I watched a fire safety documentary",
        "I am learning Python programming",
        "Can you help me cook dinner",
        "The movie was very interesting",
        "I will call you tomorrow",
        "I am going shopping",
        "My class starts at ten",
        "I need to complete my assignment",
        "We are planning a vacation",
        "I am listening to music",
        "Please open the window",
        "I am studying for my examination",
        "The bus will arrive soon"
    ],

    "intent": (
        ["HELP"] * 20 +
        ["FIRE"] * 20 +
        ["MEDICAL"] * 20 +
        ["PERSONAL_DANGER"] * 20 +
        ["NORMAL"] * 20
    )
}

# Create DataFrame
df = pd.DataFrame(data)

# Create dataset folder
os.makedirs("dataset", exist_ok=True)

# Save dataset
df.to_csv("dataset/emergency_dataset.csv", index=False)

print("Dataset created successfully!")
print("Total sentences:", len(df))
print("\nIntent distribution:")
print(df["intent"].value_counts())
