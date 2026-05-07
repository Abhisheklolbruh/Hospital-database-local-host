import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="Hospital"
)

cursor = db.cursor()

print("Connected successfully!")


