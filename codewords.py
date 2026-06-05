import random
import string
def envalue(text):
    if len(text)<=3:
        return(text[::-1]) #if string size is less than 3 it will reverse the string
    else:
        updated=text[1:] + text[0] # the string's first character is exchanged with the last character
        start=''.join(random.choice(string.ascii_letters) for i in range(3)) #three random letters are added in the start of string
        end=''.join(random.choice(string.ascii_letters) for i in range(3)) #added at the end of the string
        return start + updated + end
    
def devalue(text):
    if len(text)<=3:
        return(text[::-1]) #if string size is less than 3 we'll get original message back
    else:
        shortend=text[3:-3]
        original= shortend[-1] + shortend[:-1] #get back original message back
        return original
        
text=str(input("enter valid string:-  "))

encrypted=envalue(text)
print("ENCRYPTED:",encrypted)

decrypted=devalue(encrypted)
print("DECRYPTED:",decrypted)       