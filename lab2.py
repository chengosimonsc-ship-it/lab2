# 1. Asks for the user's name and stores it in a variable.
user_name = input("Hello! What's your name? ")

# 2. Greets them using their name.
print(f"Nice to meet you, {user_name}!")

# 3. Asks how they are feeling today.
feeling = input("How are you feeling today? ")

# 4. Responds differently if they say 'good' or 'bad'.
if feeling == 'good':
    print(f"That's wonderful to hear, {user_name}! Keep up the positive vibes!")
elif feeling == 'bad':
    print(f"I'm sorry to hear that, {user_name}. I hope things get better for you soon.")
else:
    print(f"Thanks for sharing, {user_name}!")