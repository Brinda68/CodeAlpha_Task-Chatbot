def get_response(user_input, user_name):
    user_input = user_input.lower().strip()
    
    if "hello" in user_input or "hi" in user_input or "hey" in user_input:
        if user_name:
            return f"Hi {user_name}!"
        else:
            return "Hi there!"
    
    elif "good morning" in user_input:
        return "Good morning! Hope you have a great day!"
    
    elif "good night" in user_input:
        return "Good night! Sleep well!"
    
    elif "how are you" in user_input or "how's it going" in user_input:
        return "I'm fine, thanks! How about you?"

    elif ("i'm fine" in user_input or "i am fine" in user_input or
          "i'm good" in user_input or "doing well" in user_input):
        if user_name:
            return f"Great to hear that, {user_name}!"
        else:
            return "Great to hear that!"
        
    elif "your name" in user_input:
        return "I'm Brinda, your friendly chatbot!"

    elif user_input.startswith("my name is"):
        name = user_input[10:].strip().title()
        if name:
            return f"Nice to meet you, {name}!", name
        else:
            return "I didn't catch your name. Please say 'my name is ...'"
    
    elif "thank you" in user_input:
        return "You are welcome!"
    
    elif "bye" in user_input or "goodbye" in user_input or "see you" in user_input:
        return "Goodbye! Have a nice day!"
    
    else:
        return "Sorry, I don't understand that."

print("Hi I am Brinda, your friendly chatbot.")
print("Talk to me! Type 'bye' to exit.\n")

user_name = "" 
while True:
    user_input = input("You: ").strip()
    
    response = get_response(user_input, user_name)
    if isinstance(response, tuple):
        print("Bot:", response[0])
        user_name = response[1]
    else:
        print("Bot:", response)
    
    if any(word in user_input.lower() for word in ["bye", "goodbye", "see you"]):
        break
