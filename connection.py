import sqlite3

conn=sqlite3.connect("student.db")
print("Connection is done")

curr=conn.cursor()

curr.execute("""

CREATE TABLE IF NOT EXISTS STUDENT(
   NAME VARCHAR NOT NULL,
   AGE  NUMBER(3)  NOT NULL,
   PHONE NUMBER(10)
)


""")


curr.execute(" INSERT INTO STUDENT (NAME,AGE,PHONE) VALUES(?,?,?)",("RONAK",22,8180829368))

conn.commit()
print("DONE")
curr.execute("SELECT * FROM STUDENT")

data=curr.fetchall()
for i in data:
    print(i)



# Multiple records
# data = [
#     ("RONAK", 22, "8180829368"),
#     ("AMIT", 23, "9876543210"),
#     ("RAHUL", 21, "9876543211"),
#     ("SAHIL", 24, "9876543212")
# ]

# # Insert multiple records
# curr.executemany(
#     "INSERT INTO STUDENT (NAME, AGE, PHONE) VALUES (?, ?, ?)",
#     data
# )
