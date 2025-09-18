print("hello")
name = input("What is your name? ")
print("Nice to meet you,", name + "!")
feeling = input("How are you feeling today? (good or bad) ")

if feeling.lower() == "good":
    print("That's great,", name + "! I'm glad you're feeling good. ")
elif feeling.lower() == "bad":
    print("sorry to hear that,", name + ". I hope your day gets better. ")
else:
    print("Thanks for sharing,", name + ". you have a great day!")
