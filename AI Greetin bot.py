# Greet the user
print("Hello! I am AI Bot. What's your name? : ")

# Get user input
name = input()

# Respond to the user's name
print("Nice to meet you", name,"!")

# Ask a question
print("How are you feeling today? (good/bad/sad/tired) : ")
mood = input().lower()

# Use conditonal statements to respond based on input
if mood == "good":
    print("I am glad to hear that!")
elif mood == "bad":
    print(" I'm sorry to hear that. Hope things get better soon.")
elif mood == "Sad":
    print("Ohh.. I see, don't worry things will get better.")
elif mood == "tired":
    print("Okay, Get some rest then you'll be better")
else:
    print("I see sometimes It's hard to put feelings into words.")

# End the conversation
print("It was nice chatting with you", name,"Goodbye!")