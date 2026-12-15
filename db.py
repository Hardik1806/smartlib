import psycopg

def get_connection():

    return psycopg.connect(
        host="localhost",
        dbname="student",
        user="dbuser",
        password="password"
    )
