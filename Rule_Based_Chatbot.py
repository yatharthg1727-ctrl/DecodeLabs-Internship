# Project 1 : Rule-Based AI Chatbot

print("====================================")
print("      Welcome to AI Chatbot")
print("Type 'bye' to exit the chatbot.")
print("====================================")

while True:
    user = input("\nYou: ").lower()

    if user == "hello" or user == "hi":
        print("Bot: Hello! How can I help you?")

    elif user == "how are you":
        print("Bot: I am fine. Thank you for asking!")

    elif user == "what is your name":
        print("Bot: My name is AI Chatbot.")

    elif user == "who created you":
        print("Bot: I was created using Python programming.")

    elif user == "what can you do":
        print("Bot: I can answer simple predefined questions.")

    elif user == "what is python":
        print("Bot: Python is a high-level programming language.")

    elif user == "what is ai":
        print("Bot: AI stands for Artificial Intelligence.")

    elif user == "what is machine learning":
        print("Bot: Machine Learning is a branch of AI that enables computers to learn from data.")

    elif user == "thank you" or user == "thanks":
        print("Bot: You're welcome!")

    elif user == "bye":
        print("Bot: Goodbye! Have a nice day.")
        break

    else:
        print("Bot: Sorry, I don't understand that. Please ask another question.")