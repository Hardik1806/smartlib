import os
import psycopg
from dotenv import load_dotenv

load_dotenv()
def get_connection():
    return psycopg.connect(
        host="localhost",
        dbname="smartlib",
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

