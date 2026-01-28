def chatbot():
    print("Hello! I'm a simple chatbot. Type 'bye' to exit.")
    
    # Dictionary of responses
    responses = {
        "hello": "Hi there!",
        "how are you": "I'm doing well, thank you!",
        "what's your name": "My name is SimpleBot!",
        "what do you do": "I'm here to chat with you!",
        "bye": "Goodbye! Have a great day!"
    }
    
    while True:
        # Get user input and convert to lowercase
        user_input = input("You: ").lower()
        
        # Check if user wants to exit
        if user_input == 'bye':
            print("Bot:", responses[user_input])
            break
        
        # Find response
        response = responses.get(user_input, "I'm not sure how to respond to that.")
        print("Bot:", response)

# Start the chatbot
if __name__ == "__main__":
    chatbot()