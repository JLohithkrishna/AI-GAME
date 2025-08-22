import random   # To generate random numbers

# Step 1: Generate a random number between 1 and 100
number_to_guess = random.randint(1, 100)

print("🎮 Welcome to the Number Guessing Game!")
print("I have selected a number between 1 and 100.")
print("Can you guess it?")

# Step 2: Keep asking the user until they guess correctly
attempts = 0
while True:
    guess = int(input("Enter your guess: "))
    attempts += 1

    if guess < number_to_guess:
        print("Too low! Try again.")
    elif guess > number_to_guess:
        print("Too high! Try again.")
    else:
        print(f"🎉 Congratulations! You guessed the number {number_to_guess} in {attempts} attempts.")
        break
