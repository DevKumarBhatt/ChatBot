def simple_chatbot():
    print("Chatbot: Hi! I'm a simple chatbot. Type 'bye' to exit.")
    
    while True:
        user_input = input("You: ").lower().strip()
        
        if "hello" in user_input or "hi" in user_input:
            print("Chatbot: Hello there! How can I help you today?")
        elif "how are you" in user_input:
            print("Chatbot: I'm just a bunch of code, but I'm doing great! 😊")
        elif "your name" in user_input:
            print("Chatbot: I'm ChatBot 1.0, your virtual assistant.")
        elif "time" in user_input:
            from datetime import datetime
            current_time = datetime.now().strftime("%H:%M:%S")
            print(f"Chatbot: The current time is {current_time}")
        elif "bye" in user_input or "exit" in user_input:
            print("Chatbot: Goodbye! Have a great day! 👋")
            break
        else:
            print("Chatbot: I'm not sure how to respond to that. Try asking something else.") 

# Run the chatbot 
# i made a function of the chatbot for my ease 
simple_chatbot() 