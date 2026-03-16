# Ex3.py - Guess the random number game (10-20)
import random

# Generate random integer between 10 and 20 (inclusive)
random_number = random.randint(10, 20)

# Loop until user guesses correctly
while True:
    guess_input = input("Guess a number between 10 and 20: ")
    guess = int(guess_input)
    
    if guess < 10 or guess > 20:
        print("Number out of range! Please enter a number between 10 and 20.")
        continue
    
    if guess == random_number:
        print("Congratulations! You guessed correctly!")
        break
    elif guess < random_number:
        print("Too small! Try again.")
    else:
        print("Too big! Try again.")
