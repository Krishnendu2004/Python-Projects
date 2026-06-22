print("WELCOME TO MY COMPUTER QUIZ!")
score=0

playing = input("Do you want to play the quiz? ")
if playing.lower() == "yes":
        print("Come On Buddy! Lets Start.")
else:
        quit()

answer = input("WHAT DOES CPU STANDS FOR? ")
if answer.lower() == "central processing unit":
        print("OWESOME!")
        score+=1
else:
        print("BETTER LUCK NEXT TIME BABE")

answer = input("WHAT DOES GPU STANDS FOR? ")
if answer.lower() == "graphics processing unit":
        print("CRACKED IT!")
        score+=1
else:
        print("BETTER LUCK NEXT TIME BABE")

answer = input("WHAT DOES RAM STANDS FOR? ")
if answer.lower() == "random access memory":
        print("YOU DID IT!")
        score+=1
else:
        print("BETTER LUCK NEXT TIME BABE")


answer = input("WHAT DOES ROM STANDS FOR? ")
if answer.lower() == "read only memory":
        print("WELL DONE!")
        score+=1
else:
        print("BETTER LUCK NEXT TIME BABE")

answer = input("WHAT DOES ALU STANDS FOR? ")
if answer.lower() == "arithmetic logic unit":
        print("scene!")
        score+=1
else:
        print("BETTER LUCK NEXT TIME BABE")

print("You got\t " + str(score) + " points") #str is used for integers while using it with strings
print("You got\t" + str((score/5)*100) + "%.")