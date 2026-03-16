import mysql.connector as my
#ss
con = my.connect(host = "localhost", user ="root", password="your_pass", database="test_db")

cursor = con.cursor()

cursor.execute("create database EmpDb;")

con.database = "EmpDb"
cursor.execute(""" create table emp(emp_id int primary key, name varchar(50), age int, department varchar(50), salary float)""")
cursor.close()
con.close()
##

import mysql.connector as my

con = my.connect(host = "localhost", user ="root", password="your_pass", database="test_db")

cursor = con.cursor()

while True:
    emp_id = int(input("Enter: "))
    name = input("Enter: ")
    age = int(input("Enter: "))
    dept = input("enter: ")
    salary = int(input("Enter: "))

    query = "insert into emp values({}, '{}', {}, '{}', {})".format(emp_id, name, age, dept, salary)
    cursor.execute(query)
    con.commit()
    ch = input("(y/n)")
    if ch == n:
        break

cursor.execute("select * from emp")
data = cursor.fetchall()
for i in data:
    print(i)
con.close()

##
import mysql.connector as my

con = my.connect(host = "localhost", user ="root", password="your_pass", database="test_db")

cursor = con.cursor()

no = int(input())
query = "select * from emp where emo_id =  {}".format(no)
cursor.execute(query)
data = cursor.fetchone()
print(data)

##
import mysql.connector as my

con = my.connect(host = "localhost", user ="root", password="your_pass", database="test_db")

cursor = con.cursor()
no = int(input())
query = "select * from emp where emp_id = {}".format(no)

data = cursor.fetchone()
print("data")

Newsal = int(innput())
q1 = "update emp set salary = {} where empid ={}".format(Newsal,no)
cursor.execute(q1)
con.commit()
cursor.execute("Select * from emp where emp_id={}".format(no))
data = cursor.fetchone()
print(data)





    


