import mysql.connector

# connect to the database server
try:
    conn = mysql.connector.connect(
        host='127.0.0.1',
        user = 'root',
        password = 'Rahul@25',
        # database = 'indigo' #--> ye hm line 16 ko comment out krne ke baad kr rhe hai
    )
    mycursor = conn.cursor()
    print('Connection established') 
except:
    print('Connection error')

# # create a database on the db server
mycursor.execute("CREATE DATABASE flights") 
# --> isko comment out kr diye kuki baar baar database nhi banana hai
conn.commit()
 
# # create a table
# # airport -> airport_id | code | name | City
# mycursor.execute("""
# CREATE TABLE airport(
#     airport_id INTEGER PRIMARY KEY,
#     code VARCHAR(10) NOT NULL,        ---> phir se comment out kr rhe hai kuki baar baar table nhi create krna hai yaha
#     city VARCHAR(50) NOT NULL,
#     name VARCHAR(255) NOT NULL
# )
# """)
# conn.commit()

# # Insert data to the table
# mycursor.execute("""
#     INSERT INTO airport VALUES
#     (1,'DEL','New Delhi','IGIA'),   ---> again phir se baar baar insert karna jaroori nhi hai
#     (2,'CCU','Kolkata','NSCA'),
#     (3,'BOM','Mumbai','CSMA')
# """)
# conn.commit()

# # Search/Retrieve
mycursor.execute("SELECT * FROM airport WHERE airport_id > 1")
data = mycursor.fetchall()
print(data) 

for i in data:
    print(i[3])

# # # Update
mycursor.execute("""
UPDATE airport
SET name = 'Bombay'
WHERE airport_id = 3
""")
conn.commit()

mycursor.execute("SELECT * FROM airport")
data = mycursor.fetchall()
print(data)

# # DELETE
mycursor.execute("DELETE FROM airport WHERE airport_id = 3")
conn.commit()

mycursor.execute("SELECT * FROM airport")
data = mycursor.fetchall()
print(data)


