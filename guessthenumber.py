import random 

secret_number = random.randint(1, 20)
attempts = 5
print("guess the number between 1 and 20. you have {} attempts".format(attempts))

for i in range(attempts):
    guess = int(input("Enter your guess: "))
    if guess < secret_number:
        print("Too low! Try again.")
    elif guess > secret_number:
        print("Too high! Try again.")
    elif guess == secret_number:
        print("Congratulations! You guessed the number correctly.")
        break
else:
    print("Out of attempts! The secret number was {}.".format(secret_number))
