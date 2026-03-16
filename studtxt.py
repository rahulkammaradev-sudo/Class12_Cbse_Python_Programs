# hash program
f = open("studerec.txt", "r")
a = f.readlines()
for i in a:
    b = i.split()
    for i in b:
        print(i + "#", end = '')
f.close()
print()
print("")
#-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# print words greater than 5 letter
f = open("studerec.txt", "r")
a = f.readlines()
for i in a:
    b = i.split()
    for i in b:
        if len(i) < 5:
            print(i, end=', ')
        
f.close()
print()
#-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
# reading the nuber of consonants,vowels, lower case, upper case
f= open("studerec.txt","r")
a = f.read()
vow = "aeiouAEIOU"
vowels = 0
consonants = 0
upCase = 0
lowCase = 0
for ch in a:
    if ch in vow and ch.isalpha():
        vowels += 1
    elif ch not in vow and ch.isalpha():
        consonants += 1
for ch in a:
    if ch.isupper() and ch.isalpha():
        upCase += 1
    elif ch.islower() and ch.isalpha():
        lowCase += 1
f.close()
print("Vowels: ",vowels)
print("Consonats: ",consonants)
print("uppercase: ",upCase)
print("lowercase: ",lowCase)
print()
#-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
 
