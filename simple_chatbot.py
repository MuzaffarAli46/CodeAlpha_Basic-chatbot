def get_bot_response (user_input):
    user_input  = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        return "Hello! welcome to cafe bot. how can i help you"

    elif "menu" in user_input :
        return "Today we have: Espresso, Latte, Cappuccino, and Blueberry Muffins!"

    elif "hours" in user_input :
        return "we are daily open from 7.00 AM To 8.00 PM"

    elif "price" in user_input or "cost" in user_input:
        return "Our coffees range from $3.00 to $5.50, and pastries are $4.00."
        
    else:
        return "I'm not sure I understand. Could you try asking about our 'menu , 'hours', or 'prices'?"

def start_chat_bot():
    print("🤖 CafeBot: Connection established. (Type 'quit' or 'exit' to leave)")

    while True :
        user_message = input("You")

        if user_message in ["quit", "exit", "bye"]:
            print ("🤖 cafebot: Goodbye! have a wonderful day")
            break 

        response = get_bot_response (user_message)
        print (f"🤖cafebot: {response}")
if __name__ == "__main__":
    start_chat_bot()
  
