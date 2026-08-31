# Basic Rule-Based Chatbot 🤖

A simple console-based **rule-based chatbot** built in Python that responds to predefined user inputs like greetings and farewells.

## 📋 Description

This beginner-friendly chatbot uses `if-elif` logic to match user input against a predefined set of phrases and reply accordingly. It's a great introduction to conditional logic, functions, loops, and basic input/output handling in Python — no AI or external libraries required.

## ✨ Features

- Responds to common greetings (`hello`, `hi`, `hey`)
- Responds to casual questions (`how are you`, `what is your name`)
- Recognizes farewells (`bye`, `goodbye`, `exit`, `quit`) and ends the chat
- Handles simple variations and partial matches (e.g., "what's your name?")
- Provides a fallback response for unrecognized input
- Includes a `help` command to show example phrases
- Runs in a continuous loop until the user says goodbye

## 🧠 Key Concepts Used

- `if-elif` statements — for matching user input to responses
- Functions — for organizing response logic and the chat loop
- Loops (`while`) — for continuous conversation until exit
- Input/Output — for reading user messages and printing replies

## 🚀 How to Run

1. Make sure you have **Python 3** installed.
2. Clone or download this repository.
3. Run the chatbot from your terminal:

   ```bash
   python basic_chatbot.py
   ```

4. Start chatting! Type `bye` at any time to end the conversation.

## 💬 Example Conversation

```
Chatbot: Hi! I'm a simple chatbot. Type 'bye' to end our chat.

You: hello
Chatbot: Hi!

You: how are you
Chatbot: I'm fine, thanks! How about you?

You: what is your name
Chatbot: I'm a simple rule-based chatbot.

You: bye
Chatbot: Goodbye!
```

## 🗂️ Recognized Phrases

| User Input           | Chatbot Reply                              |
|-----------------------|---------------------------------------------|
| hello / hi / hey      | Hi! / Hello there! / Hey! How can I help?   |
| how are you           | I'm fine, thanks! How about you?            |
| what is your name     | I'm a simple rule-based chatbot.            |
| what can you do       | I can chat with you using a few predefined replies! |
| help                  | Shows example phrases                       |
| thank you / thanks    | You're welcome!                             |
| bye / goodbye / exit / quit | Goodbye! (ends the chat)              |

## 📁 Project Structure

```
basic-chatbot/
├── basic_chatbot.py   # Main chatbot script
└── README.md          # Project documentation
```

## 🛠️ Requirements

- Python 3.x (no external libraries required — uses only the standard library)

## 🔮 Possible Future Improvements

- Add more predefined phrases and responses
- Use basic NLP (e.g., keyword scoring) for more flexible matching
- Add a GUI using Tkinter
- Log conversation history to a file

## 📄 License

This project is open source and available for personal or educational use.
