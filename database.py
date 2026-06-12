import mysql.connector

def get_connection():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="19/12/2006",
        database="student_management"
    )
    return conn