import csv
def Create():
    with open("studcsv.csv", 'a', newline = '') as f:
        s = csv.writer(f)
        while True:
            roll = int(input("enter: "))
            name = input("enter: ")
            mark = int(input("enter: "))
            l = [roll, name, mark]
            s.writerow(l)
            ch =input("y/n: ")
            if ch.lower() == 'n':
                break
Create()
def Display():
    with open("studcsv.csv", 'r') as f:
        s = csv.reader(f)
        next(s)
        rolls = int(input("Enter rool no to search: "))
        flag = False
        for i in s:
            if not i:
                continue
            if int(i[0]) == rolls:
                print("record found: ", i)
                flag = True
        if flag == False:
            print("record not found")
Display()

        
        
    
