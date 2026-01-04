import random

max_value = int(input("Enter a maximum value: "))

n = random.randint(1, max_value)

for _ in (range(1, 6)):

    print(f"This is guess #{_}, you have {5 - _} more guesses after this one.")
    guess = int(input("Enter your guess: "))

    diff = guess - n

    if diff == 0:
        
        print("You win!")
        print("You have guessed the right number, ", n)
        quit()

    elif (diff < (-0.25 * max_value)):

        print("WAY too low!")

    elif (diff < 0):

        print("Too low!")
    
    elif (diff > (0.25 * max_value)):

        print("WAY too high!")

    elif (diff > 0):

        print("Too high!")

if (diff != 0):

    print("That's the end of the game.")
    print(f'The correct number was {n}.')