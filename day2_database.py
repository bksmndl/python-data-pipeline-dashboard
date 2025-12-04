import sqlite3

connection = sqlite3.connect("mydatabase.db")
cursor = connection.cursor()

# Get user details
name = input("Enter student name: ")
age = int(input("Enter age: "))

# Insert data
cursor.execute("INSERT INTO students (name, age) VALUES (?, ?)", (name, age))
connection.commit()

# Display results
cursor.execute("SELECT * FROM students")
rows = cursor.fetchall()

print("\nStudent Table Data:")
for row in rows:
    print(row)

connection.close()

    