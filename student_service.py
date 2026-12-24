from database import get_connection

class StudentService:
    def view_students(self):
        connection=get_connection()
        cursor=connection.cursor()
        cursor.execute("""
        select*from tblstudents;
""")
        for r in cursor.fetchall():
            print(r)

    def register_student(self):
        stu_id=int(input("please enter the student id"))
        stu_name=input("please enter the name of the student")
        class_name=input("please enter the class name of the student")
        section=input("please enter the section of the student")
        roll_no=int(input("please enter the roll no of the student"))

        connection=get_connection()
        cursor=connection.cursor()
        cursor.execute(f"""
        insert into tblstudents(student_id,student_name,class_name,section,roll_number) values({stu_id},{stu_name},{class_name},{section},{roll_no});
""")
        connection.commit()
        print("student successfully registered")
        cursor.close()
        connection.close()
    def borrow_history(self):
        stu_id=int(input("please enter the studen id of the student whose history is required :"))
        connection=get_connection()
        cursor=connection.cursor()
        cursor.execute(f"""
        select t.transaction_d ,b.title, t.issue_date,t.due_date, t.return_date ,t.fine, t.status from tbltransactions t join tblbooks b on t.book_id=b.book_id where t.student_id={stu_id} order by t.issue_date;

""")
        connection.commit()
        cursor.close()
        rows=cursor.fetchall()
        if not rows:
            print("No history found")
        else:
            print(rows)