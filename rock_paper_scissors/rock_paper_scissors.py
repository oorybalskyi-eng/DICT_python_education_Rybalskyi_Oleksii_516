import random

name = input("Enter your name: ")
print(f"Hello, {name}")

rating = 0

with open("rating.txt", "r") as file:
    for line in file:
        player, score = line.split()

        if player == name:
            rating = int(score)
            break

options = input()

if options == "":
    options = ["rock", "paper", "scissors"]
else:
    options = options.split(",")

print("Okay, let's start")

while True:
    user = input()

    if user == "!exit":
        print("Bye!")
        break

    if user == "!rating":
        print(f"Your rating: {rating}")
        continue

    if user not in options:
        print("Invalid input")
        continue

    computer = random.choice(options)

    index = options.index(user)
    other_options = options[index + 1:] + options[:index]
    half = len(other_options) // 2

    if user == computer:
        print(f"There is a draw ({computer})")
        rating += 50

    elif computer in other_options[:half]:
        print(f"Sorry, but the computer chose {computer}")

    else:
        print(f"Well done. The computer chose {computer} and failed")
        rating += 100
