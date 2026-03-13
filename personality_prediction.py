def predict_personality(text):
    text = text.lower()

    traits = {
       "Leadership": ["lead", "leader", "manage", "organize", "guide", "leadership"],
       "Teamwork": ["team", "teamwork", "collaborate", "group", "together"],
       "Communication": ["communicate", "communicating", "communication", "present", "speak", "discuss"],
       "Creativity": ["creative", "innovative", "design", "idea", "innovation"],
       "Analytical Thinking": ["analyze", "analysis", "research", "problem", "data", "solve"]
    }

    print("\nPredicted Personality Traits:")

    for trait, keywords in traits.items():
        score = sum(1 for word in keywords if word in text)

        if score >= 2:
            level = "High"
        elif score == 1:
            level = "Medium"
        else:
            level = "Low"

        print(f"{trait}: {level}")


while True:
    print("\nEnter CV text (or type 'exit' to quit):")
    cv_text = input("> ")

    if cv_text.lower() == "exit":
        print("Exiting program...")
        break

    predict_personality(cv_text)


#pip install scikit-learn        