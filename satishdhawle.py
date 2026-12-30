print('hello world')
print("welcome to our first python program")
print("Anshika mittal is a very good girl ")

# comments(comments are not readable in python and also comments are denoted by #)

# print("hello guys")
# print("soumya mittal is very lazy person")

# variables in python
name = "Anshika mittal"

print("hii",name,"you nare qualified in second round olmpiyard exam ")
print("Hii my dear friend ", name,"how are you ?")

age = 18 
print("My age is",age)
print(name,age, "year old")


# 1. text data (type 1)
#  string
# customer_name = "maithili"
# print("customer name is:",customer_name)
# print("the data type of customer_name is:",type(customer_name))

# 2. Numeric data(type 2)

# 2.1 Integer data type (complete Number )
Order_quantity = 45
age = 22
print("Order_quantity data type is :" , type(Order_quantity))
print("age data type is :" ,type(age))

# 2.2 Float data type ( Decimal number)
Order_amount = 855.89
print("Order_amount data type is :" , type(Order_amount))

# 2.3 complex data type (imagnery part)
a = 3 + 4j
print("a data type is :" , type(a))

# 3. Boolean data  (True/False)
is_paid = True
print(is_paid, type(is_paid))

# 4. sequence data (type 4) 

# 4.1 list data type 
cities = ["Mumbai","kolkata","madras","pune"]
print(cities)
print(type(cities))

# 4.2 tuple data type
dimension = (1980,1995,1990)
print(dimension)
print(type(dimension))

# 4.3 range data type (last number chod ke sare bnumber print hota hai )
num = range(1,11)
print(list(num))
print(type(num))

# 5. mapping type
# dictonary
dict = {
    "Name" : "Anshika",
    "Age" : 17,
    "Branch" : "ai and data science"
}
print(dict)
print(type(dict))

# set type
# 5.1 set 
m = {1,2,3,4,1,2}
print(m)
print(type(m))

# None type 
# None 
remarks = None
print(remarks , type(remarks))

# Learning operators

# 1. Arithmetic operator 
a = 42 
b = 34 
print(a+b)
print(a*b)
print(a-b)

# 2. assignment operator
value = 78
print(value)

value /= 10
print(value)

# 3. comparison operator
a = 12 
b = 45
print(a < b)
print(a>b)

# Logical operator
x1 = 5
x2 = 15
x3 = 25 
x4 = 35 

print((x1<x2)and (x3>x4)) # both are true then give true any one true they give false
print((x1<x2)or(x3>x4))
print(not(x1<x2))

# Identity operator
m1 = 100
m2 = 100
print(m1 is m2 )


# membership operator
print("m" not in "mango")

# Input and Typecasting

# name = input("enter the name here: ")
# print("welcome",name)

# age = int(input("Enter the age here:"))
# age += 3
# print(age)

# convert number to str
# sales = 50000
# text = "Total sales : " + str(sales)
# print(text)

# Total sales calculator 

# product = input("enter the product name:")
# quantity = int(input("Enter the quatity sold:"))
# price_unit = float(input("Enter the unit price of product:"))

# Total_Sales = quantity* price_unit

# print("product name :",product)
# print("Total_Sales",Total_Sales)

# create a python program to generate an employee salary slip 
# employee_name = input("Enter the employee name: ")
# Basic_salary = int(input("Enter the basic salary: "))
# bonus = float(input("Enter the bonus: "))
# tax_percentage = int(input("Enter the tax percentage :"))

# Gross_salary = Basic_salary + bonus
# tax_amount = (Gross_salary*tax_percentage)/100
# Net_salary = Gross_salary - tax_amount

# print("Employee Name : ",employee_name)
# print("Basic_salary: ",Basic_salary)
# print("bonus: ",bonus)
# print("tax_percentage: ",tax_percentage)
# print("Gross_salary: ",Gross_salary)
# print("tax_amount: ",tax_amount)
# print("Net_salary: ",Net_salary)

# string indexing

name = "Anshika"
print(name)
print(name[6])
print(name[-4])

# string slicing

item = "laptop 14 pro max "
print(item)
print(item[0:11])

text = "Data Analysis"
print(text[0:13:2])

# REVERSE (sare words ko reverse kar deta hai )
print(text[::-1])

# string metods in python (VERY IMPORTANT) ********************************
 
text1 = "         hello python learners       "

# Remove space 
print("Remove spaces:",text1.strip())

# convert capital letters
print("capital letters:",text1.upper()
                            .strip())

# convert proper case (means all words first letter in capital )
print("capital letters:",text1.title()
                            .strip())

# convert to lower case 
print("capital letters:",text1.lower()
                            .strip())

# replace anthor world
print("replace python word with java :",text1.replace("python" , "java")
                                             .strip())

# count occurrences of a letter of world 
print("count of e :",text1.count("e"))

# chek if text start wuth something
print(text1.startswith("h"))       # shuru mein stip laga sakte hai bad mein nahi

#  check if text end with something
print(text1.strip().endswith("s"))

# check if only numbers are present in data 
text2 = "8305360753"
print(text2.isnumeric())

msg = " welcome to python course "
# split string into list of words
word = msg.split()
print(word)

# join back with space
join_text = " ".join(word)
print(join_text)

# find position of letter
print(text1.strip().find("o"))

# Extract domain
email_id = "anshikamittal649@gmail.com"
domain = email_id[email_id.find("@") +1: ]
print(domain)


# IF ELSE CONDITIONS

# age = int(input("Enter your age : "))

# if age >= 18:
#     print("qualified for voting")
# else: 
#     print(" not qualified for voting")

# PYTHON NESTED IF AND MULTIPLE CONDITIONS
# print("check your eligibility")

# age = int(input("Enter the age:"))

# if age>=18:
#     id_no = int(input("Enter the id_no: "))
#     if id_no == 17223:
#         print("You can enter")
#     else:
#         print("id_no is Wrong")
# else:
#     print("the age is not valid")

# age = int(input("Enter the age:"))
# residence = input("are you in india? : ")

# if age>= 18 and residence == "india":
#     print("you are qwualified for driving lisence")
# else:
#     print("you are not qwualified for driving lisence")

# ASSIGNMENT SET 1 - MULTI- LEVEL VERIFICATION SYSTEM

# security_code = int(input("Enter the security code: "))
# if security_code == 49321:
#     department = input("Enter your department: ")
#     if department == "Finance":
#         accses = input("Enter how much time you accses: ")
#         if accses>= 5:
#             print("accses granted , welcome to meeting room")
#         else:
#             print("accses level is not sufficient")
#     else:
#         print("Wrong department")
# else:
#     print("Wrong security_code")

# Online exam login 
# user_id = input("Enter your user id :")
# if user_id == "Anshika mittal":
#     password = int(input("Enter your password:"))
#     if password == 769854:
#         subject = input("Enter your subject: ")
#         if subject == "Python":
#             print("take your exam peacefully")
#         else:
#             print("invalid subject")
#     else:
#         print("invalid password")
# else:
#     print("invalid user id")

# FOR LOOP 
# 1. BASIC LOOP 
# for i in range(1,11):
#     print(i)

# # print character 
# word = "python"
# for alphabet in word:
#     print(alphabet)

# word2 = "Sql"
# for j in range(1,11):
#     print(word2)

# # loop through list 
# items = ["pen","Book","coppy"]
# for item in items:
#     print(item)

# #  EVEN NUMBERS
# for i in range(0,11,2):
#     print(i)

# #  ODD NUMBERS
# for i in range(1,11,2):
#     print(i)

# ## total calculation
# marks = [78,56,34,23]
# total = 0
# for m in marks:
#     total += m
# print("total:" ,total)

# # cleaned cities
# cities = [ "  MumBai","PuNe  " ,"CHENNAI"]
# cleaned = []
# for c in cities:
#     cleaned.append (c.strip().title())
# print(cleaned)

# # loops with if condition
# number = [23,14,2,6,38,0,7]
# for n in number:
#     if n > 10:
#         print(n,"is grater than 10")
#     else:
#         print(n," is not grater than 10")

# # loops with if condition
# number = [23,14,2,6,38,0,7]
# for n in number:
#     if n % 2 == 0:
#         print(n,"is even number")
#     else:
#         print(n," is odd number")

# # extract last digit of ids 
# ids = ["emp1-001122", "emp2-890034 "]
# for i in ids:
#     print(i[-4:])


# WHILE LOOP
# 1. BASIC LOOP
i = 1
while i<=10:
    print(i)
    i+=1

n=5
while n>0:
    print(n)
    n-=1
# Ask the user untill valid input
# num = ""
# while  not num.isnumeric():
#     num = input("Enter the number:")
#     print("please enter any number")
# print("number will be accepted:",num)
        
# while loop in list 
items = ["Apple","Lichi","Mango"]
i = 0
while i<len(items):
    print(items[i])
    i += 1

# using break
x = 1
while x <= 10:
    if x == 5 :
        break
    print(x)
    x+=1

# using continue
y = 0
while y < 10:
    y += 1
    if y % 2 != 0 :
        continue
    print(y)

# password system
# password = ""
# atempts = 0
# while password != "admim123" and atempts<3:
#     password= input("enter the password: ")
#     atempts += 1
#     if password == "admin123":
#         print("password right")
#         break
#     else:
#         print("password wrong")
#     if atempts == 3:
#         print("atempt expired")

# CREATE LISTS

fruits = ["Apple","Banana","Lichi","Mango"]
# print(fruits)
# print(fruits[0]) # item acces with indexing
# print(fruits[-3])

# # UPDATE LIST
# fruits[0]= "orange"
# print(fruits)

# # Add items in list 
# fruits.append("grapes")
# print(fruits)
# fruits.insert(1,"pine apple") # perticular index mein value add karna
# print(fruits)

# # remove a item in list
# fruits.remove("Mango")
# print(fruits)
# fruits.pop() # rendomly item removed in list
# print(fruits)

# SLICING IN LIST
nums = [10,20,30,40,50]
print(nums[0:])
print(nums[-3:])

# looping 
for f in fruits :
    print("fruits=",f)

# CREATE TUPLE
fruits = ("Apple","Banana","Lichi","Mango")
print(fruits)

# INDEXING in tuple
print(fruits[0])
print(fruits[-1])

# slicing in tuple
nums = (10,20,30,40,50)
print(nums[-3:-1])

# looping 
for i in fruits:
    print("Fruits:",i)
# length in tuple
print(len(fruits))
# concatination in tuple
a = (1,2)
b = (3,4)
print(a + b)
# packing and unpacking
data = ("Laptop",60000,"Black")
Product , price , colour = data
print(Product,price,colour)

# Nested tuple inside list 
employee = [("E101","Rohit","pune"),("E102","sneha","bastar")]
for employee_id , name , city in employee:
    print(employee_id,name,city)

# DICTIONARY IN PYTHON
student = {"name":"Anshika","age":17,"city":"Pune"}
print(student)
#  accesing  values
print(student["name"])
print(student["city"])

# adding values
student["marks"] = 67
print(student)
student["city"] = "mumbai"
print(student)

# removing 
student.pop("age")
print(student)

# DICTIONARY METHODS
print(student.keys())
print(student.values())
print(student.items())
print(student.get("name"))

# looping 
for k in student:
    print(k, student[k])  # k is key and student[k] is value

# Nested dictionary
employee = {
    "E101" : {"name":"Anshika","city":"delhi"},
    "E102" : {"name":"riya","city":"kolkata"}
}
print(employee["E102"]["city"])

# mapping wrong : correct
mapper = {
    "mombai" : "mumbai",
    "kolketta" : "kolkata"
}
print(mapper["mombai"])

# sets 
fruits = {"apple","banana","apple","mango"}
print(fruits)
fruits.add("orange")
fruits.discard("banana")
print(fruits)
# set operation
a = {1,2,3,4}
b = {5,6,7,3,2}
union = a.union(b)
print(union)
in_section = a.intersection(b)
print(in_section)
print("difference:",b-a)
print("symetric difference:",a^b)
# remove duplicates
cities = ["mumbai","pune","kolkata","delhi","pune"]
unique = set(cities)
print("unique cities:",unique)
# missing values 
a = {"excel","powerbi","python"}
b = {"excel","python"}
missing = a - b
print("missing valure:",missing)

## range + loops (very important)*****************************************
# print 1 to 5
for i in range(1,6):
    print(i)
# print even numbers
for i in range(0,22,2):
    print(i)
# print odd numbers 
for i in range(1,21,2):
    print(i)
# loop through list using index
items = ["pen","book","coppy"]
for i in range (len(items)):
    print(items[i])
# employee id create 
for i in range(1,11):
    print("emp-",i)
# create a years list
years = []
for y in range(2015,2027):
    years.append(y)
print(years)
# clean city name using range
city = ["DElhi "," pUne", "  RAchi"]
clean =[]
for c in  city:
    clean.append(c.strip().title())
print(clean)

# string list and function (def,return)
def greet():
    print("Hello python learners")
    print("learning function")
greet()

def welcome(name): # name is called parameter because it is an variable
    print("Welcome:",name)
welcome("anshika") # anshika is argument because it ia a value assign

def add(a,b):
    print("a+b:",a+b) # print value sirf ek bar use kar sakte hai
    print("a*b:",a*b)
add(30,47)

def add(a,b):
    return a+b
sum = add(10,30) #  yaha return use kiya gaya hai isliye hum sum ko kabhi bhi call kar sakte hai
print(sum)

def add(a,b):
    return a+b
def multiple(x):
    return x*2
result = multiple(add(10,30))
print(result)

def clean_text(value):
    return value.strip().title()
output = clean_text("   KOlkaTTa")
print(output)

def fix_city(city):
    city = city.lower().strip()
    city = city.replace("mombai","mumbai")
    city = city.replace("kolkatta","kolkata")
    return city.title()
print(fix_city("   patthalgoan  "))

def get_year(code):
    return code[-4:]
print(get_year("laptop-0002999"))

def is_valid_email(email):
    return "@" in email and "." in email
print(is_valid_email("anshika535@gmail.com"))

def total_salary(basic,bonus):
    return  basic + bonus
print(total_salary(30000,20000))

def stats(nums):
    return min(nums) , max(nums) 
print(stats([10,20,30]))

def clean_list(values):
    cleand = []
    for v in values:
        cleand.append((v.strip()).title())
    return cleand
print(clean_list([" muMbai   "," pUnE"]))

# # FILE HANDLING *****************************************************************
# #READING FULL FILE 
# with open ("sample.txt","r") as f:
#     print(f.read())

# # reading line by line
# with open ("sample.txt","r") as f:
#     for line in f :
#         print(line.strip().title())

# # writing 
# with open ("notes.txt","w") as f:
#     f.write("DAY - 20  file handling\n")
#     f.write("learning python is so crazy\n")

# # Apending
# with open("notes.txt","a") as f :
#     f.write("appending new content\n")

# # cleaning data in file
# cleaned = []
# with open ("sample.txt","r") as f:
#     for line in f:
#         cleaned.append(line.strip().title())
# with open ("clean_output.txt","w") as f:
#     for city in cleaned:
#         f.write(city + "\n")

# # counting lines
# count = 0
# with open ("sample.txt","r") as f:
#     for _ in f :
#         count += 1
#     print("Total lines:",count)


# # reader
# import csv
# with open ("sample_orders.csv")as f:
#     reader = csv.reader(f)
#     for row in reader:
#         print(row)

# # dict reader 
# import csv 
# with open ("sample_orders.csv") as f:
#     reader = csv.DictReader(f)
#     for row in reader:
#         print(row["customer_name"],row["product"])

# # total sales
# total = 0
# with open("sample_orders.csv") as f:
#     reader = csv.DictReader(f)
#     for row in reader:
#         total += int(row["quantity"])*int(row["price"])
# print("total sales:",total)

# # cleaned 
# raipur = []
# with open ("sample_orders.csv") as f:
#     reader = csv.DictReader(f)
#     for row in reader:
#         if row["city"] == "Raipur":
#             raipur.append(row)
#             # print(raipur)
# with open ("cleaned_raipur.csv","w",newline="")as f:
#     writer = csv.DictWriter(f,fieldnames=reader.fieldnames)
#     writer.writeheader()
#     writer.writerows(raipur)
#     print("cleaned_raipur")

# # writting cleaned data to csv
# cleaned_rows = []
# with open ("sample_orders.csv","r")as f:
#     reader = csv.DictReader(f)
#     for row in reader :
#         row["customer_name"]= row["customer_name"].strip().title()
#         cleaned_rows.append(row)
#     print(cleaned_rows)

# NUMPY ARRAYS AND DATA CLEANING

# import numpy as np

# print("=== CREATING ARRAY ===")
# arr = np.array([10,20,30])
# print(arr)
# print(type(arr))

# (" === INDEXING AND SLICING ===")
# print(arr[1])
# print(arr[0:2])

# print("=== VECTORIZE OPERATION ===")
# print(arr + 5)
# print(arr * 2)
# print(arr ** 2)

# print(" === NUMPY FUNCTIONS === ")
# print(arr.sum())
# print(arr.mean())
# print(arr.min())
# print(arr.max())

# print("=== DATA CLERANING EXAMPLES ===")
# data = np.array([10,-20,30,-40,50])
# clean = data[data >= 0]
# print("cleaned data:",clean)

# marks = np.array([50,45,-1,90,-1,89])
# marks[marks == -1] = marks[marks != -1].mean() # -1 replacing in average of non negative values
# print(" filed missing marks:",marks)

# cities = np.array(["mUmbai ","PUNE" , "DelHI ","mumbai"])
# cities = np.char.strip(cities)
# cities = np.char.title(cities)
# print(cities)

import pandas as pd
# # LOAD CSV FILES
df = pd.read_csv("employee_data.csv")
print(" === ROW DATA === ")
print(df.head()) # df.head only top 5 record print]
# print(df)

# print(" === BOTTOM DATA === ")
# print(df.tail()) # df.tail only bottom 5 record print

# # BASIC INFORMATION
# print("Shape:" ,df.shape)
# print("colums name:" ,df.columns)
# print(df.info())

# print(" ==== CLEAN EMPLOYEE_NAME ==== ")
# # clean employee_name
# df["employee_name"] = df["employee_name"].str.strip().str.title()
# print(df.head())

# print(" ==== CLEAN CITY ==== ")
# # clean city names
# df["city"] = df["city"].str.strip().str.title()
# print(df.head())

# print(" ==== CLEAN DEPARTMENT ==== ")
# # clean department names
# df["department"] = df["department"].str.strip().str.title()
# print(df.head())

# print(" === ONLY CLEAND TEXT COLUMN PRINT ===")
# print(df[["employee_name","city","department"]].head())

# # Remove duplicates 
# print("duplicate rows:",df.duplicated().sum()) # total duplicate row kitna hai
# df = df.drop_duplicates() # ye duplicate row ko hatata hai
# print(df)


# # Filter data
# df["city"] = df["city"].str.strip().str.title()
# mumbai_data = df[df["city"] == "Mumbai"]
# print(mumbai_data)

# print("Total rows of mumbai:" ,mumbai_data.shape[0])
# heigh_salary = df[df["salary"] > 60000]
# print(heigh_salary)
# print("total rows of high_salary:",heigh_salary.shape[0])

# # Sort data 
# # sort by salary
# sort_salary = df.sort_values("salary",ascending = False) # if ascending = true print ascending order and ascending= false give decending order result
# print(sort_salary.head())

# # sort by joining year

# sort_joining_year = df.sort_values("joining_year",ascending = True)
# print(sort_joining_year.head())

# # ADD NEW COLUMNS **********************************
# # salary category
# df["salary_category"] = df["salary"].apply(
#     lambda x: "High" if x>= 60000 else "midium" if x >= 50000 else "low")
# print(df.head())
# # experience years 
# df["experience"] = 2026 - df["joining_year"]
# print(df.head())

# # group by operations
# # average salary by department
df["department"] = df["department"].str.strip().str.title()
averg_salary_dept = df.groupby("department")["salary"].mean()
print(averg_salary_dept)

# # total salary by city
total_salary_city = df.groupby("city")["salary"].sum()
# print(total_salary_city)
# print("total city:",total_salary_city.shape[0])

# # employee count by department
# count_dept = df.groupby("department")["employee_id"].count()
# print(count_dept)

# # EXPORT CLEAND DATA (SORT BY SARALY)
# sort_salary = df.sort_values("salary",ascending = False) 
# # print(sort_salary.head())
# sort_salary.to_csv("emloyee_sorted_salary.csv",index=False)

# ADVANCE PANDAS 
import pandas as pd
df = pd.read_csv("employee_data.csv")
print(df.head())

# employee from delhi
df["city"] = df["city"].str.strip().str.title()
delhi_emp = df[df["city"] == "Delhi"]
print(delhi_emp)

# high salary employee
high_salary = df[df["salary"]>= 60000]
print(high_salary.head())

# multiple conditions
delhi_high = df[(df["city"] == "Delhi") & (df["salary"]>= 50000)]
print(delhi_high)

delhi_mumbai = df[(df["city"] == "Delhi") | (df["city"] == "Mumbai")] 
print(delhi_mumbai)

# using isin()
df["department"] = df["department"].str.strip().str.title()
it_and_finance = df[df["department"].isin(["It", "Finance"])]
print(it_and_finance)
print("total rows od if and finance:",it_and_finance.shape[0])

# delhi_and_mumbai = df[df["city"].isin(["Delhi", "Mumbai"])]
# print(delhi_and_mumbai)
# print("total rows or delhi and mumbai:",delhi_and_mumbai.shape[0])

# sorted multiple columns 
sorted_muti = df.sort_values(["department","salary"] , ascending =[True,False])
print(sorted_muti)

# GROUP BY OPERATIONS
# multiple aggrigation
salary_stats = df.groupby("department")["salary"].agg(["min", "max", "mean" , "count"])
print(salary_stats)

sort_avg_salary = averg_salary_dept.sort_values(ascending = True)
print(sort_avg_salary)
print("sort_avg_salary total rows:",sort_avg_salary.shape[0])


