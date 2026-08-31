"""
Task 4: Basic Chatbot
A simple rule-based chatbot using if-elif, functions, loops, and input/output.
"""


def get_response(user_input):
    """Return a predefined reply based on the user's input."""
    text = user_input.lower().strip()

    if "hello" in text or "hi" in text:
        return "Hi!"
    elif "how are you" in text:
        return "I'm fine, thanks!"
    elif "bye" in text:
        return "Goodbye!"
    elif "name" in text:
        return "I'm a simple rule-based chatbot."
    elif "help" in text:
        return "You can say: hello, how are you, bye."
    else:
        return "Sorry, I didn't understand that. Try saying 'hello', 'how are you', or 'bye'."


def chat():
    """Run the chatbot loop until the user says bye."""
    print("Chatbot: Hi! Type 'bye' to end the chat.")

    while True:
        user_input = input("You: ")

        if user_input.strip() == "":
            continue

        response = get_response(user_input)
        print(f"Chatbot: {response}")

        if "bye" in user_input.lower():
            break


if __name__ == "__main__":
    chat()