# Guess the number
import random as rn

target = rn.randint(1, 100)

while True:
    User_Input = input("Guess the Number (or Type 'Q' to Quit the game): ")

    if User_Input.upper() == "Q":
        break

    try:
        User_Input = int(User_Input)
    except ValueError:
        print("You entered an incorrect value. Please enter a number from 1 to 100.")
        continue

    if User_Input == target:
        print("You guessed the correct number 🎉\nCongratulations!")
        break
    elif User_Input < target:
        print("You guessed a smaller number")
    else:
        print("You guessed a bigger number")

print("---- GAME OVER ----")
