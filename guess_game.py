secret_number=10
attempts = 0
while True:
    guess=int(input("Guess a number(1-20): "))

    attempts+=1

    if guess>secret_number:
        print("Too high")
    elif guess<secret_number:
        print("Too low")
    else:
        print("You guessed it right")
        break
print(f"Good job! You got it in {attempts} attempts")
