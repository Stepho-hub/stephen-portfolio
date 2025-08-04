# Guess Game
import random

number = random.randint(1, 100)
guess = None
tries = 0

print("I'm thinking of a number between 1 and 100.")

while guess != number:
    guess = int(input("Take a guess: "))
    tries += 1
    if guess < number:
        print("Too low.")
    elif guess > number:
        print("Too high.")
    else:
        print(f"Correct! You guessed it in {tries} tries.")
