import pymysql

connection = pymysql.connect(
    host="localhost",
    user="root",
    password="123456",
    database="library"
)

if connection.open:
    print("Connected")
else:
    quit("Connection error")