import random
valid=True
number=str(random.randint(0,9))
print("guess a number btn 0-9")
print("game ends when you get 1hero")
while valid:
    guess=input("give your best guess")
    if guess==number:
        print("you win,the number is",number)
        break
    else:
        print("try again")