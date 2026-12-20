create table tblbooks(
    book_id integer constraint book_id primary key,
    title varchar(200) constraint title not null,
    author varchar(200) constraint author not null,
    category varchar(200),
    total_quantity integer,
    available_quantity integer
);
create table tblstudents(
    student_id integer constraint stu_id primary key,
    student_name varchar(100) constraint stu_name not null,
    class_name varchar(100),
    section varchar(100),
    roll_number integer
);
create table tbltransactions(
    transaction_id integer constraint trans_id primary key,
    book_id integer references tblbooks(book_id),
    student_id integer references tblstudents(student_id),
    issue_date date,
    due_date date,
    return_date date,
    fine decimal,
    trans_status varchar(100)
);


