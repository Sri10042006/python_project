import random

# Generate a random number between 1 and 100
a = random.randint(1, 100)

while True:
    # Get user input
    b = int(input("Guess the number (between 1 and 100): "))
    
    if b < 1 or b > 100:
        print("Please enter a number within the range 1 to 100.")
        continue

    # Check the guess
    if a == b:
        print("-------------------------------------")
        print("----------- Your Guess is Correct -----------")
        break
    elif a > b:
        print("-------------------------------------")
        print("----------- Your Guess is Low -----------")
    else:
        print("-------------------------------------")
        print("----------- Your Guess is High -----------")