from book_service import BookService
from student_service import StudentService

def main():
    book=BookService()
    book.view_books()
    student=StudentService()
    student.view_students()



main()