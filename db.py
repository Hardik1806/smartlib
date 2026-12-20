import psycopg

connection = psycopg.connect(
    host="localhost",
    dbname="smartlib",
    user="smartlib_user",
    password="smartlib_dev_123"
)
cursor=connection.cursor()
cursor.execute("select * from tblbooks;")
records_books=cursor.fetchall()
for i in records_books:
    print(i)

cursor.execute("insert into tblstudents (student_id,student_name,class_name,section,roll_number) values (03,'ramesh','B.tech','C',1);")
connection.commit()
cursor.execute("select * from tblstudents;")
records_student=cursor.fetchall()
for i in records_student:
    print(i)

cursor.close()
connection.close()