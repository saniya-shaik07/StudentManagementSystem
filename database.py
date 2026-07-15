import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="S@niy@Sk123",
    database="student_management"
)

cursor = connection.cursor()

