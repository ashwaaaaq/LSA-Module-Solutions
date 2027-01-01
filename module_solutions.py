# 1 
# option A

# 2
# option B

# 3
# option A

# 4
# option A

# 5
# option B

# 6
# option C

# 7
# option B

# 8
# option C

# 9
# option B

# 10
# option B

# 11
# option B

# 12
# option A

# 13
# option B

# 14
# option B

# 15
# option C

# 16
# option A

# 17
# option B

# 18
# option C

# 19
# option B

# 20
# option A

# 21
# option B

# 22
# option B

# 23
# option C

# 24
# option B

#25 >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
# customer = input("Enter the email: ")
# email = customer.strip().lower()

# if "@" in email:
#     username, domain = email.split("@")
    
#     print("USername:",username)
#     print("Domain:",domain)
#     print("Valid email format")
# else:
#     print("Invalid Email")

#26 >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>

# sales = [1200, 2500, 1800, 3000, 900, 2500, 1500]

# total = sum(sales)
# print("Total:",total)

# average = total/len(sales)
# print("Average:",average)

# print("Sales above 2000 are,")
# for sale in sales:
#     if sale > 2000:
#         print(sale)
        
# duplicate = list(set(sales))
# print("Sales:",duplicate)

# des = sales.sort(reverse=True)
# print("Sales in descending order is",des)

# print("Second Highest:",sales[1])

#27 >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>

# students = (
#     ("Rahul", 85),
#     ("Priya", 92),
#     ("Aisha", 78),
#     ("John", 92),
#     ("Meena", 65)
# )

# print("Student Names:")
# for name, marks in students:
#     print(name)
    
# print(" ")

# highest = max(students, key=lambda x: x[1])
# print("Student with Highest Marks:", highest)

# print(" ")

# average = sum(x[1] for x in students) / len(students)
# print("Average Marks:", average)

# print(" ")

# print("The students who scored above 80 are:")
# for name, marks in students:
#     if marks > 80:
#         print(name)

#28 >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>

# inventory = {
#     "Laptop": 5,
#     "Mouse": 20,
#     "Keyboard": 10,
#     "Monitor": 3
# }
# print("products with stock less than 6 are")
# for product, stock in inventory.items():
#     if stock < 6:
#         print(product)

# inventory["Mouse"] = 15
# inventory["Printer"] = 8

# print("Total stock:", sum(inventory.values()))
# print("Updated inventory:", inventory)

#29 >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>

# marks = {
#     "Rahul": 78,
#     "Priya": 92,
#     "Aisha": 45,
#     "John": 85,
#     "Meena": 35,
#     "David": 67
# }

# students = [name for name, mark in marks.items() if mark >= 60]
# print("Students who scored 60 or above:", students)

# passed = {name: mark for name, mark in marks.items() if mark >= 40}
# print("Students who passed:", passed)

# high_marks = [mark for name, mark in marks.items() if mark > 75]
# print("Marks above 75:", high_marks)

#30 >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>

# num = int(input("Enter a number: "))

# if num > 1:
#     for i in range(2, num):
#         if num % i == 0:
#             print("Not a prime number")
#             break
#     else:
#         print("Prime number")
# else:
#     print("Not a prime number")


# print("Factors:", end=" ")

# for i in range(1, num + 1):
#     if num % i == 0:
#         print(i, end=" ")

# temp = abs(num)
# total = 0

# while temp > 0:
#     digit = temp % 10
#     total = total + digit
#     temp = temp // 10

# print("\nSum of digits:", total)

#31 >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>

# def largest(numbers):
#     return max(numbers)

# numbers = [111, 223, 435, 786, 365, 2004]
# print("Largest number:", largest(numbers))

# def average(*args):
#     return sum(args) / len(args)

# print("Average:", average(111, 223, 435, 786, 365, 2004))

# check = lambda n: "Even" if n % 2 == 0 else "Odd"

# print("Number is:", check(10))


#32 >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>

# class Employee:

#     def __init__(self, name, id, salary):
#         self.name = name
#         self.id = id
#         self.__salary = salary

#     def display(self):
#         print("Employee Name:", self.name)
#         print("Employee ID:", self.id)
#         print("Salary:", self.__salary)

#     def update_salary(self, salary):
#         self.__salary = salary

# class Manager(Employee):

#     def __init__(self, name, id, salary, department):
#         super().__init__(name, id, salary)
#         self.department = department


# m = Manager("Ashwaq", 245522, 96000, "Data Science")

# m.display()
# print("Department:", m.department)

# m.update_salary(60000)

# print("\nAfter updating salary:")
# m.display()
# print("Department:", m.department)

#33 >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>

# try:
#     a = int(input("Enter first number: "))
#     b = int(input("Enter second number: "))

#     result = a / b

#     print("Result:", result)
#     print("Division successful!")

# except ZeroDivisionError:
#     print("Cannot divide by zero!")

# except ValueError:
#     print("Invalid input! Please enter numbers.")

# finally:
#     print("Program completed!")

#34 >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>

# import csv
# import json

# students = []

# for i in range(3):
#     print("Enter details of student", i + 1)

#     name = input("Enter name: ")
#     age = int(input("Enter age: "))
#     marks = int(input("Enter marks: "))

#     students.append({
#         "name": name,
#         "age": age,
#         "marks": marks
#     })

# try:
#     with open("students.csv", "w", newline="") as file:
#         writer = csv.DictWriter(file, fieldnames=["name", "age", "marks"])
#         writer.writeheader()
#         writer.writerows(students)

#     print("CSV file created successfully!")


#     with open("students.csv", "r") as file:
#         reader = csv.DictReader(file)

#         print("\nStudent Records:")
#         for row in reader:
#             print(row)


#     with open("students.json", "w") as file:
#         json.dump(students, file, indent=4)

#     print("\nJSON file created successfully!")


# except FileNotFoundError:
#     print("File not found!")

# except PermissionError:
#     print("Permission denied!")

# except OSError:
#     print("File error occurred!")


#35 >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>

# import numpy as np
# sales = np.array([1200, 1500, 1800, 2000, 2500])

# print("Sales Array:", sales)

# print("Total Sales:", np.sum(sales))
# print("Average Sales:", np.mean(sales))

# print("Maximum Sales:", np.max(sales))
# print("Minimum Sales:", np.min(sales))

# print("Sales multiplied by 2:", sales * 2)

# print("Data Type:", sales.dtype)
# print("Memory Occupied:", sales.nbytes, "bytes")


#36 >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>

# import numpy as np

# arr = np.arange(1, 13)
# arr = arr.reshape(3, 4)
# print("Reshaped Array:")
# print(arr)

# print("Second Row:", arr[1])

# print("Elements greater than 6:", arr[arr > 6])
# print("Sum:", np.sum(arr))

# print("Shape:", arr.shape)
# print("Dimensions:", arr.ndim)

#37 >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>

# import pandas as pd

# data = {
#     "Name": ["Rahul", "Priya", "Aisha", "John", "Meena"],
#     "Age": [22, 24, 21, 23, 22],
#     "Marks": [78, 92, 65, 85, 55]
# }

# df = pd.DataFrame(data)

# print("First three records:")
# print(" ")
# print(df.head(3))

# print(" ")
# print(df[["Name", "Marks"]])

# print("\nAverage Marks:", df["Marks"].mean())

# print("\nStudents scoring above 75:")
# print(df[df["Marks"] > 75])

# print("\nShape:", df.shape)

#38 >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>

# import pandas as pd

# data = {
#     "Name": ["Rahul", "Priya", "Aisha", "John", "Meena"],
#     "Age": [22, None, 21, 23, None],
#     "Salary": [25000, 30000, None, 28000, 32000]
# }

# df = pd.DataFrame(data)

# print("Missing Values:")
# print(df.isnull())

# print("\nMissing Values Count:")
# print(df.isnull().sum())

# df["Age"] = df["Age"].fillna(df["Age"].mean())

# df["Salary"] = df["Salary"].fillna(df["Salary"].mean())

# print("\nCleaned DataFrame:")
# print(df)
