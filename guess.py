import random
n=random.randint(1,100)
guess=0
while guess!=n:
    guess=int(input("Guess the number: "))
    if guess<n:
        print("Too low, try again.")
    elif guess>n:
        print("Too high, try again.")
print("Congratulations! You guessed the number.")