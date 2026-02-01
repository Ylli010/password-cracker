my_password="ab8!"
alphabet="abcdef!"


for i in range(0,len(my_password)): 
    found = False
    for j in range(0,len(alphabet)):
        if my_password [i] == alphabet[j]:
            print("Character recognized: ", alphabet[j])
            found=True    
            break
    if found != True:
        print("The alphabet does not contain the character \"" + my_password[i] + "\"")

