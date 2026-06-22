import random
import string

def generatepass(length,upper,lower,number,symbols):
    characters=''
    if upper:
        characters +=string.ascii_uppercase
    if lower:
        characters +=string.ascii_lowercase
    if number:
        characters +=string.digits
    if symbols:
        characters +=string.punctuation
    
    password=''.join(random.choice(characters) for x in range(length))

length=int(input("Enter the password length:"))
upper=input("Include Uppercase yes/no:").lower()== 'yes'
lower=input("Include Lowercase yes/no:").lower()=='yes'
number=input("Include Numbers yes/no:").lower()=='yes'
symbols=input("Include Symbols yes/no:").lower()=='yes'
password=generatepass(length,upper,lower,number,symbols)
print(password)