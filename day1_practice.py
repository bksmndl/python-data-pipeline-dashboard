name = input("Enter you name !!")
print("Hello,", name, "Welcome to Python.")

num = int(input("Enter a number.."))
if num % 2 == 0:
    print("Number is Even")
else :
    print("Number is Odd")

mylist = [12,54,23,64,14]
print("First number of list is ",mylist[0])
print("Last number of list is ",mylist[-1])
total = sum(mylist)
print("The sum of all numbers of list is ",(total)) 

book = {"title": "Maths", "author": "Sharma", "year": 2024 }
print(book["title"])
print(book["author"])

def square(n):
    return n*n 
print(square(3))  
print(square(5)) 