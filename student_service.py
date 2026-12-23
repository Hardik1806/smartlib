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


        