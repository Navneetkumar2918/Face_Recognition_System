import mysql.connector

conn=mysql.connector.connect(host="localhost",username="root",password="Navneet1234@@",database="face_recognizer")
my_cursor=conn.cursor()

my_cursor.execute("show databases")

data = my_cursor.fetchall()

print(data)

conn.close()