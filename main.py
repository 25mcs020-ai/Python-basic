# A static guessing game
secret_number = 7

guess = int(input("Guess a number between 1 and 10: "))

if guess == secret_number:
    print("🎉 Correct! You guessed it.")
elif guess < secret_number:
    print("Too low! Try a higher number next time.")
else:
    print("Too high! Try a lower number next time.")