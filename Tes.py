import random

number = random.randint(1, 100)

print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 100.")
print("You have 10 attempts to guess the number.")

print("\n1. Easy (10 attempts)")
print("2. Medium (5 attempts)")
print("3. Hard (3 attempts)")
difficulty = int(input("Please select the difficulty level: "))


while True:
    if difficulty == 1:
        attempts = 10
        break
    elif difficulty ==2:
        attempts = 5
        break
    elif difficulty ==3:
        attempts = 3
        break
    else:
        print("Invalid difficulty level. Please select 1, 2, or 3.")
        exit()

print("\nGreat! You gave selected", difficulty, "Difficulty level.")
print("Let's start the game!")

count = 0

while attempts > 0:
    guess =int(input("Guess the number: "))
    count += 1

    if guess == number:
        print("Congratulations! You guessed the correct number in", count, "attempts.")
        break
    elif number < guess:
        print("Incorrect! The number is less than", guess, ".")
    elif number > guess:
        print("Incorrect! The number is greater than", guess, ".")
    else:
        print("Invalid input. Please enter a number between 1 and 100.")

    attempts -= 1

if attempts == 0:
    print("Sorry, you've run out of attempts. The correct number was", number, ".")
