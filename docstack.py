stack = []

def Push():
    Doc_ID = int(input("Enter the Doctor ID: "))
    Doc_Name = input("Enter the Name of the Doctor: ")
    Mob = int(input("Enter the Mobile Number of the Doctor: "))
    Special = input("Enter the Specialization: ")
    if Special.upper() == 'ENT':   
        stack.append([Doc_ID, Doc_Name, Mob, Special])
        print("Doctor added successfully!")
    else:
        print("Only ENT specialization doctors are allowed.")
def Pop():
    if stack == []:
        print("stack empty")
    else:
        print("popped item:", stack.pop())
def Peek():
    if stack == []:
        print("stack empty")
    else:
        print("The top of the stack is: ", stack[-1])
def Disp():
    if  stack ==  []:
        print("stack empty")
    else:
        for i in reversed(stack):
            print()

    
Push()
Pop()
Peek()
Disp()
