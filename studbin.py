import pickle
l = []
def create():
    with open("studerec.dat", "ab") as f:
        while True:
            roll = int(input("enter: "))
            name = input("enter: ")
            marks = int(input("enter: "))
            record = [roll, name, marks]
            pickle.dump(record,f)
            print(record)
            ch = input("do you want to add more records?(y/n)")
            if ch.lower() == 'n':
                break

def update():
    with open("studerec.dat", "rb+") as f:
        flag = False
        rollno = int(input("Enter roll no to edit: "))
        
        try:
            while True:
                Pos = f.tell()         # current file position
                s = pickle.load(f)     # load a single record
                if s[0] == rollno:
                    print("Details: ", s)
                    s[2] = int(input("Enter new marks: "))
                    f.seek(Pos)        # go back to the start of this record
                    pickle.dump(s, f)  # overwrite record
                    print("Updated: ", s)
                    flag = True
                    break
        except EOFError:
            pass
        
        if not flag:
            print("Record not found")


def Display():
    with open("studerec.dat", "rb") as f:
        rollno  = int(input("Enter Roll Numbber to Find"))
        flag = False
        try:
            while True:
                s = pickle.load(f)
                if s[0] == rollno:
                    print("Details: ", s)
                    flag = True
                    break
                
            
        except EOFError:
            pass

        if flag == False:
            print("record")



def DisplayAll():
    with open("studerec.dat", "rb") as f:
        try:
            while True:
                s = pickle.load(f)
                print(s)
            
        except EOFError:
            pass



def Delete():
    record = []
    with open("studerec.dat", "rb") as f:
        try:
            while True:
                s = pickle.load(f)
                if s[2] > 60:
                    record.append(s)
        except EOFError:
            pass
    with open("studerec.dat", "wb") as f1:
        for i in record:
            pickle.dump(i, f1)
        



import pickle
#-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def clean_file():
    clean = []
    with open("studerec.dat", "rb") as f:
        try:
            while True:
                record = pickle.load(f)
                if (
                    isinstance(record, list) and
                    len(record) == 3 and
                    isinstance(record[0], int) and
                    isinstance(record[1], str) and
                    isinstance(record[2], int) and
                    record[2] <= 100
                ):
                    clean.append(record)
        except (EOFError, Exception):
            pass

    with open("studerec.dat", "wb") as f:
        for r in clean:
            pickle.dump(r, f)
    
    print(f"{len(clean)} valid records kept.")

import pickle

def fresh_start():
    with open("studerec.dat", "wb") as f:
        pickle.dump([1, "rahul", 90], f)
        pickle.dump([2, "bob", 75], f)
        pickle.dump([3, "charlie", 60], f)

