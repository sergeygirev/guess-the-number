from random import randint

x = randint(1, 10)
# print(x)
user_num = 0
attempt = 0

while True:
    print("Guess a number between 1 and 10")
    user_num = int(input("Your guess:"))
    attempt += 1
    if user_num == x:
        print(f"Congratulations! You've guessed the number {x} in {attempt} attempts.")
        break   
    elif user_num < x:
        print("Too low! Try again.")
    else:
        print("Too high! Try again.")
