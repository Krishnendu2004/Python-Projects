def add(num1,num2):
    return num1+num2
def sub(num1,num2):
    return num1-num2
def mul(num1,num2):
    return num1*num2
def div(num1,num2):
    return num1/num2
def mod(num1,num2):
    return num1%num2


print("#########")
print("CALCULATOR")
print("1:ADD")
print("2:SUBSTRACTION")
print("3:MULTIPLICATION")
print("4:DIVISION")
print("5:MODULUS")
print("6:QUIT")
while True:
    option =input("Enter an option to start the operation:(1,2,3,4,5,6): ")
    if option in ('1','2','3','4','5','6'):
     num1=int(input("Enter a Number: "))
     num2=int(input("Enter a Number: "))

    
     if option == '1':
        print("Result is:",add(num1,num2))
        break
     elif option == '2':
        print("Result is:",sub(num1,num2))
        break
     elif option == '3':
        print("Result is:",mul(num1,num2))
        break
     elif option == '4':
        print("Result is:",div(num1,num2))
        break
     elif option == '5':
        print("Result is:",mod(num1,num2))
        break
     elif option== '6':
        print("Finishing.....")
     
    else:
        print("INVALID.TRY NEXT TIME!")
    

        

        