import random
a = [1, 4, 23, 63, 90, 67, 209, 102]
print(a)

b = int(input("Enter a number to guess: "))

c = random.choice(a)

if b > c:
    print("Guess a little lower.")
elif b < c:
    print("Guess a little higher.")
else:
    print("Correct!")