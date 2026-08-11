import sqlite3

# cursor 
# wil help insering record and fetch the data 
# fetching data 
# any sql command we use cursor to run all sql quies

connection = sqlite3.connect('student.db')

cursor = connection.cursor()

table_info = '''CREATE TABLE STUDENT(NAME VARCHAR(25),
CLASS VARCHAR(25), SECTION VARCHAR(25), MARKS INT)'''

cursor.execute(table_info)
cursor.execute("""INSERT INTO STUDENT VALUES ('AMIT', 'Data Science', 'C', 94)""")
cursor.execute("""INSERT INTO STUDENT VALUES ('JUHI', 'Data Analytics', 'B', 88)""")
cursor.execute("""INSERT INTO STUDENT VALUES ('SUNIL', 'Data Engineering', 'C', 58)""")
cursor.execute("""INSERT INTO STUDENT VALUES ('MAHESH', '', 'C', 94)""")
cursor.execute("""INSERT INTO STUDENT VALUES ('NEHA', 'Machine Learning', 'A', 91)""")
cursor.execute("""INSERT INTO STUDENT VALUES ('ROHIT', 'Artificial Intelligence', 'B', 76)""")
cursor.execute("""INSERT INTO STUDENT VALUES ('PRIYA', 'Cyber Security', 'A', 89)""")
cursor.execute("""INSERT INTO STUDENT VALUES ('RAHUL', 'Cloud Computing', 'C', 67)""")
cursor.execute("""INSERT INTO STUDENT VALUES ('POOJA', 'Web Development', 'B', 82)""")
cursor.execute("""INSERT INTO STUDENT VALUES ('KARAN', 'Software Engineering', 'A', 95)""")
cursor.execute("""INSERT INTO STUDENT VALUES ('ANJALI', '', 'B', 74)""")
cursor.execute("""INSERT INTO STUDENT VALUES ('VIKAS', 'Data Science', '', 69)""")
cursor.execute("""INSERT INTO STUDENT VALUES ('SNEHA', 'Data Analytics', 'C', 85)""")
cursor.execute("""INSERT INTO STUDENT VALUES ('MOHIT', 'Data Engineering', 'B', 72)""")
cursor.execute("""INSERT INTO STUDENT VALUES ('DIVYA', 'Artificial Intelligence', 'A', 98)""")
cursor.execute("""INSERT INTO STUDENT VALUES ('AMAN', 'Machine Learning', 'C', 61)""")
cursor.execute("""INSERT INTO STUDENT VALUES ('KAVYA', 'Computer Science', 'B', 79)""")
cursor.execute("""INSERT INTO STUDENT VALUES ('NIKHIL', '', 'A', 87)""")
cursor.execute("""INSERT INTO STUDENT VALUES ('RIYA', 'Cloud Computing', 'C', 64)""")
cursor.execute("""INSERT INTO STUDENT VALUES ('DEEPAK', 'Cyber Security', 'B', 81)""")
cursor.execute("""INSERT INTO STUDENT VALUES ('MEERA', 'Web Development', '', 90)""")
cursor.execute("""INSERT INTO STUDENT VALUES ('ARJUN', 'Software Engineering', 'C', 55)""")
cursor.execute("""INSERT INTO STUDENT VALUES ('SIMRAN', 'Data Science', 'A', 93)""")
cursor.execute("""INSERT INTO STUDENT VALUES ('VARUN', 'Data Analytics', 'B', 77)""")
cursor.execute("""INSERT INTO STUDENT VALUES ('TANVI', '', 'C', 68)""")

print('Inserted record : ')

DATA = cursor.execute('''SELECT * FROM STUDENT''')


print(DATA)

for row in DATA:
    print(row)

connection.commit()
connection.close()