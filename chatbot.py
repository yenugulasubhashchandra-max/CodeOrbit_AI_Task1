print("🤖 Welcome to My AI Chatbot!")
print("Type 'bye' to exit.")

while True:
    user = input("You: ").lower()

    if user == "hello" or user == "hi":
        print("Bot: Hello! Nice to meet you 😊")

    elif user == "how are you":
        print("Bot: I'm doing great! How are you?")

    elif user == "what is your name":
        print("Bot: My name is Bot.")

    elif user == "what can you do":
        print("Bot: I can answer simple questions and have a basic conversation.")

    elif user == "what is ai":
        print("Bot: AI stands for Artificial Intelligence. It refers to the simulation of human intelligence in machines that are programmed to think and learn like humans.")

    elif user == "thank you":
        print("Bot: You're welcome! If you have any more questions, feel free to ask.")

    elif user == "bye":
        print("Bot: Okk Byee ! Have a great day 👋")
        break

    else:
     print("Bot: Sorry, I don't understand that. Try asking something else.")