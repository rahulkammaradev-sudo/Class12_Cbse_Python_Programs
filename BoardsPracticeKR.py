# string
s = "abcdefghijklmnopqrstuvwxyz"

# list
l = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

# tuple
t = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)

# dict
d = {
    "name": "rahul",
    "age": 16,
    "lang": "python",
    "level": "intermediate"
}


lsint = ["1 2 3 4 5"]
k = 2
for i in lsint:
    lsnew = i.split()
    print(lsnew[-k::]+lsnew[:-k:])

def runLengthEncoder(stri):
    tempstr = ""
    c = 0
    tempItrable = stri[0]
    for i in stri:
         
         if i == tempItrable:
             c += 1
             continue
         else:
             tempstr = tempstr + tempItrable + str(c)
             tempItrable = i
             c=1
    print(tempstr)
runLengthEncoder("aabbeeddaa")


def linearSearch(sentence):
    s = sentence.split()
    tempS = s[0]
    for i in s:
        if len(s) > len(tempS):
            tempS = i

def fibonacii(n):
    n = int(input("enetr nth: "))
    i = 2
    a = 0
    b = 1
    while i <n:
        c = a + b
        a = b
        b = c
        print(c)
        i =i+1


def groupBySign(l):


    
    
    

