import mysql.connector

connection = mysql.connector.connect(
    host="host",
    user="root",
    password="1122222",
    database="student_management"
)

cursor = connection.cursor()

