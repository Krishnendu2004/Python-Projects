name=input("Type your name: ")
print("Welcome",name,"to the great Treasure Hunt")
points =0

answer =input("You Are on a Bridge now.Start by Moving ahead either by walking or Riding the car that stopped near the bridge(Walk/Ride):")
if answer == "Walk":
    answer=input("Check all way the road to become more rich.Check Beneath the Bush or near the river.(Bush/River:)")
    if answer == "Bush":
        answer=input("Beware of the Snake and move on until you find a rock with a cross label.If found print yes else no(Yes/No:)" )
        if answer == "Yes":
         answer=input("You get bonus of 20 points")
         points +=20
        elif answer == "No":
         answer=input("Use Your Energy Wisely...")
        else:
         print(input("Not a valid option.Please Type a valid answer."))
    if answer == "River":
       answer=input("Check If already a Boat is present in the destination.Type an option(Already present/Not)")
       if answer == "Already present":
          answer=input("Bonus point of 50 is offered.")
          points+=50
       elif answer== "No":
          answer=input("Until a boat arrives wait")
       else:
          answer=input("Not a valid option.Please Type a valid answer.")                
           

if answer =="Ride":
    answer=input("You Are A Roller Coaster in finding the Treasure and move until you rich near the river.Choose swim/Boat to move further (Choose/Swim:")
    if answer == "Swim":
       answer=input("20 points Bonus:)")
       points+=20
    elif answer == "Boat":
       answer=input("You Lose Since the treasure is inside the River.")
       answer=input("Better Luck Next Time.")
       points-=points
    else:
       answer=input("Not a valid option.Please Type a valid answer.")   
print("Points:",points)
if points >= 50:
    print("Congratulations",name,"You Found the Treasure and Won the Game!")
else:
    print("Sorry",name,"You Lost the Game!")
print("SEE YOU NEXT TIME DEAR!")