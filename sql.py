import sqlite3

#connect to sqlite
connection=sqlite3.connect('student.db')

#create a coursor to insert record,create table,retrieve
cursor=connection.cursor()

#create the table
table_info = """CREATE TABLE IF NOT EXISTS STUDENT(
    NAME VARCHAR(25),
    CLASS VARCHAR(25),
    SECTION VARCHAR(25),
    MARKS INT
);"""


cursor.execute(table_info)

#inser some more records
cursor.execute('''Insert Into STUDENT Values('DEZIK','data science','A',90)''')
cursor.execute('''Insert Into STUDENT Values('JACK','human science','B',80)''')
cursor.execute('''Insert Into STUDENT Values('JILL','computer science','A',85)''')
cursor.execute('''Insert Into STUDENT Values('HARRY','data science','C',75)''')

#display all the records
print("the inserted records are")

data=cursor.execute('''Select * From STUDENT''')

for row in data:
    print(row)

#close the connection
connection.commit()
connection.close()    
