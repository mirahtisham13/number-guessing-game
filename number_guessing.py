import random
number = int(random.randint(1, 100))

while True:
    try:
        your_guess = int(input("Guess the number between 1 and 100. "))
        if your_guess > number:
            print("Too High")
        elif your_guess < number:
            print("Too Low")
        else:
            print("Correct Guess")
            break
    except ValueError:
        print("Invalid Input. Please enter a number")
