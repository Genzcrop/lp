def chatbot(): 
    print("Chatbot: Hello! Welcome to Airline Support.") 
    print("Type 'exit' to end the chat.\n") 
 
    while True: 
        user = input("You: ").lower() 
 
        if user == "exit": 
            print("Chatbot: Thank you! Have a nice day ") 
            break 
 
        elif "hello" in user or "hi" in user: 
            print("Chatbot: Hello! How can I assist you today?") 
 
        elif "book" in user or "ticket" in user: 
            print("Chatbot: You can book tickets on our website or app.") 
 
        elif "status" in user or "flight" in user: 
            print("Chatbot: Please provide your flight number to check status.") 
 
        elif "baggage" in user or "luggage" in user: 
            print("Chatbot: Baggage allowance is 15-25 kg depending on your ticket.") 
 
        elif "cancel" in user: 
            print("Chatbot: Your ticket can be canceled from 'My Trips' section.") 
 
        elif "refund" in user: 
            print("Chatbot: Refund will be processed within 5-7 working days.") 
 
        else: 
            print("Chatbot: Sorry, I didn't understand. Can you rephrase?") 
 
if __name__ == "__main__": 
    chatbot()