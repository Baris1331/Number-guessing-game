import random
number = random.randint(1,10)
guess=0

while guess != number:

    guess = int(input("guess number:"))

    if (guess < number):
        print("Try again")
    elif(guess > number):
        print("Try again")
    else:
        print("you won!!")
