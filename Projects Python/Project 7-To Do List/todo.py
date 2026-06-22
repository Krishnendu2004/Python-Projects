todo=[]
def add():
    item=input("Enter an item that is to be added in the list:")
    todo.append(item)
    print(f"{item} is added to the list")
def display():
    for index,item in enumerate (todo):
        print(f"{index}-{item} in the list")
def remove():

    index= int(input("Enter the index nmber to be removed(todo):"))
    if 0<=index<len(todo):
     removed=todo.pop(index)
     print(f"{removed} removed from the list")
     display()
    else:
       print("Invalid")

print("#########")
print("TO-DO LIST")
print("1:ADD ITEM TO THE LIST")
print("2:DISPLAY ITEMS IN THE LIST")
print("3:REMOVE AN ITEM FROM THE LIST")
print("4:QUIT")
while True:
    option =input("Enter an option to start the operation:(1,2,3,4): ")
    if option in ('1','2','3','4'):
    
     if option == '1':
        add()
       
     elif option == '2':
        display()
       
     elif option == '3':
        remove()
        
    
     elif option== '4':
        print("Finishing.....")
        break
     
    else:
        print("INVALID.TRY NEXT TIME!")
    

        

        