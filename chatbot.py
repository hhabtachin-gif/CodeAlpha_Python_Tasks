"""Task 4: Basic Chatbot - a simple rule-based chatbot for the terminal."""
import random
from datetime import datetime

RESPONSES = {
    ("hello", "hi", "hey"): ["Hello! How can I help you?", "Hi there! What's up?"],
    ("how are you",): ["I'm doing great, thanks for asking! How about you?"],
    ("your name", "who are you"): ["I'm PyBot, a simple chatbot made with Python."],
    ("help",): ["You can say hello, ask my name, ask for the time, or say bye."],
    ("thanks", "thank you"): ["You're welcome!", "Happy to help!"],
    ("python",): ["Python is a great language! Simple and powerful."],
}


def get_reply(message):
    message = message.lower().strip()

    if "time" in message:
        return f"The time is {datetime.now().strftime('%H:%M')}."
    if "date" in message or "today" in message:
        return f"Today's date is {datetime.now().strftime('%B %d, %Y')}."

    for keywords, replies in RESPONSES.items():
        if any(k in message for k in keywords):
            return random.choice(replies)

    return "Sorry, I didn't understand that. Type 'help' to see what I can do."


def main():
    print("=== PyBot ===")
    print("Type 'bye' to exit.\n")

    while True:
        user = input("You: ").strip()
        if not user:
            continue
        if user.lower() in ("bye", "exit", "quit"):
            print("PyBot: Goodbye! Have a great day!")
            break
        print(f"PyBot: {get_reply(user)}")


if __name__ == "__main__":
    main()
