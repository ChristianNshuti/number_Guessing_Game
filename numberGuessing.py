import random

number = random.randint(1,100)
looping = True
while looping == True:
    guess = input("Enter a number to guess: ")
    if int(guess) == number:
        print("You 've got it")
        looping = False
        break

    elif int(guess) < number:
        print("Higher")

    elif int(guess) > number:
        print("Lower")

    else:
        print("Invalid input")