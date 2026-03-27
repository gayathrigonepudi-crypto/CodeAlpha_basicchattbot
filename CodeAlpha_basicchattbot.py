import random
import datetime

def chatbot():
    print("🤖 Mini ChatGPT is running! Type 'bye' to exit.\n")

    name = ""

    while True:
        user_input = input("You: ").lower()

        # Greeting
        if any(word in user_input for word in ["hi", "hello", "hey"]):
            responses = ["Hello there!", "Hi! 😊", "Hey! How can I help you?"]
            print("Bot:", random.choice(responses))

        # Asking name
        elif "my name is" in user_input:
            name = user_input.replace("my name is", "").strip()
            print(f"Bot: Nice to meet you, {name}! 😊")

        # Remember name
        elif "what is my name" in user_input:
            if name:
                print(f"Bot: Your name is {name} 😄")
            else:
                print("Bot: I don't know your name yet!")

        # How are you
        elif "how are you" in user_input:
            print("Bot: I'm doing great! Thanks for asking 💙")

        # Time
        elif "time" in user_input:
            now = datetime.datetime.now()
            print("Bot: Current time is", now.strftime("%H:%M:%S"))

        # Joke
        elif "joke" in user_input:
            jokes = [
                "Why did the computer get cold? Because it forgot to close Windows! 😂",
                "Why do programmers prefer dark mode? Because light attracts bugs! 🐛",
                "Why did the laptop go to therapy? Too many tabs open! 😆"
            ]
            print("Bot:", random.choice(jokes))

        # Exit
        elif any(word in user_input for word in ["bye", "exit", "quit"]):
            print("Bot: Goodbye! Have a great day 👋")
            break

        # Default smart reply
        else:
            smart_replies = [
                "Hmm... tell me more 🤔",
                "That's interesting!",
                "Can you explain that a bit more?",
                "I'm still learning, but I like this conversation 😄"
            ]
            print("Bot:", random.choice(smart_replies))

chatbot()