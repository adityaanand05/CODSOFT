import pyjokes
import country_capitals
import wikipedia

print("Hydra: Hello! I am Hydra, your personal assistant. My master how can I help you today?")
print("Write 'joke' for a joke, 'who is/what is [topic]' for info, or 'capital of [country]' for capitals.")
print("Type 'exit', 'quit', or 'stop' to end the conversation.")

userio = {
    "greeting": {
        "keywords": ["hello", "hlo", "hi", "hey"],
        "response": "Hello, User! I am Hydra."
    },
    "identity": {
        "keywords": ["hydra", "who are you", "what is your name"],
        "response": "My master, I am Hydra! Your personal assistant."
    },
    "creator": {
        "keywords": ["who created you", "who is your creator", "who made you"],
        "response": "I was created by Aditya, a software developer."
    },
    "bye": {
        "keywords": ["bye", "goodbye", "see you"],
        "response": "Goodbye! Have a great day!"
    },
    "thanks": {
        "keywords": ["thanks", "thank you", "appreciate it"],
        "response": "You're welcome! Happy to help."
    },
    "ai": {
        "keywords": ["what is ai"],
        "response": "Artificial Intelligence simulates human intelligence using machines."
    },
    "python": {
        "keywords": ["what is python"],
        "response": "Python is a popular, beginner-friendly programming language."
    },
    "help": {
        "keywords": ["help", "assist me", "support"],
        "response": "Write 'joke' for a joke, 'who is/what is [topic]' for info, or 'capital of [country]' for capitals."
    }
}

while True:
    user_i = input("You: ").lower()

    if user_i in ["exit", "quit", "stop"]:
        print("Hydra: Goodbye! Have a great day!")
        break

    got_response = False

    for value in userio.values():
        if any(keyword in user_i for keyword in value["keywords"]):
            print(f"Hydra: {value['response']}")
            got_response = True
            break

    if not got_response:
        if "joke" in user_i:
            print("Hydra:", pyjokes.get_joke())

        elif "who is" in user_i or "what is" in user_i:
            try:
                query = user_i.replace("who is", "").replace("what is", "").strip()
                print("Hydra:", wikipedia.summary(query, sentences=2))
            except:
                print("Hydra: Sorry, I couldn't find that on Wikipedia.")

        elif "capital of" in user_i:
            country = user_i.split("capital of")[-1].strip()
            capital = country_capitals.get_capital(country)
            if capital:
                print(f"Hydra: The capital of {country} is {capital}.")
            else:
                print(f"Hydra: Sorry, I don't know the capital of {country}.")

        else:
            print("Hydra: Sorry, I don't understand that.")
