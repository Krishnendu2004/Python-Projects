import random
userwins=0
compwins=0
options =["rock","paper","scissors"]
while True:
    user_inp=input("Type Rock/Scissors/Paper/Q for Quit:").lower()
    if user_inp == "q":
        break
    if user_inp not in options:
        continue
   
    randno=random.randint(0,2)
    comppick=options[randno]
    print("Computer Picked",comppick,".")

    if user_inp =="scissors" and comppick =="rock":
     print("YOU WON")
     userwins+=1

    elif user_inp =="paper" and comppick =="scissors":
     print("YOU WON")
     userwins+=1

    elif user_inp =="rock" and comppick =="paper":
     print("YOU WON")
     userwins+=1
    
    else:
       print("Computer Wins!")
       compwins+=1

print("YOU WON "+str(userwins)+" times")
print("COMPUTER WON "+str(compwins)+" times")
print("GOODBYE BABE!"+"\n"+"LOVE YOU AND SEE YOU NEXT TIME")