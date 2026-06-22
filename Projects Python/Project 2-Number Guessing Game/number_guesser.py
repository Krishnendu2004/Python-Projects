import random
guess=0
top_guess=input("Enter a Number:")
if top_guess.isdigit():
    top_guess=int(top_guess)
    if top_guess <0:
        print("PLease enter an appropriate integer greater than 0 next time!")
        quit()
else:
    print("Enter an appropriate digit next time!")
    quit()

randomguess=random.randint(0,top_guess)
guess+=1

while True:
    userguess=input("Make a guess:")
    userguess=int(userguess)
    if randomguess == userguess:
        print("You Got it Babe")
        break
    elif  userguess < randomguess:
        print("Your Guess is Below the number")
    else:
        print("Your Guess is Above the number")