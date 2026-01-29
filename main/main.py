from fastapi import FastAPI
from pydantic import BaseModel

from typing import Dict, List


# Pydantic is the backbone of data validation in FastAPI. It’s used to define request and response models,
#  ensuring that incoming data is parsed, validated, and converted into proper Python 
# types before your endpoint logic runs

# 🔹 Role of Pydantic in FastAPI

# Validation: Pydantic checks that incoming request data matches the expected types (e.g., int, str, List[str]).
# Parsing: It automatically converts compatible types (e.g., "123" → int).
# Serialization: When returning responses, Pydantic models ensure consistent JSON output.
# Integration: FastAPI uses Pydantic models directly in route definitions, so you don’t need to write manual validation code.

# Define a Pydantic model
class Student(BaseModel):
    id: int
    name: str
    subjects: List[str] = []


app = FastAPI()
\
# Endpoint using the model
@app.post("/1-students/")
def create_student(student: Student):
    return {"message": f"Student {student.name} created", "data": student}

# Understanding why Pydantic BaseModel is used is very important for FastAPI

# Pydantic BaseModel is used to define the structure of the request body.
# FastAPI automatically validates the data against this model.
# It ensures every field has the correct type (string, int, etc.).
# It converts JSON into a clean Python object you can use directly.
# It also auto-generates Swagger documentation based on the model.
# pip install fastapi uvicorn



# If you don’t use BaseModel, here’s what will happen:
# You will receive raw JSON as dict, not clean typed data.
# You must manually validate everything (types, missing fields, formats).
# No automatic error messages → you must write your own error handling.
# Swagger UI will not show proper request schema, making API unclear.
# More code, more bugs, harder to maintain.

# In short:
# ➡️ FastAPI becomes like normal Flask — no auto-validation, no auto-parsing, no auto-docs.



# Request model
class UserRequest(BaseModel):
    name: str
    age: int

@app.get("/")
def root():
    return {"message": "FastAPI running successfully!"}

# GET API
@app.get("/2-items/{id}")
def get_items(id: int):
    return {"message": f"Item endpoint is called with Id: {id}",
            "data": "GET API",
            "statusCode": 200 }


# http://127.0.0.1:8000/docs -- It will open the Swagger UI

# POST API
@app.post("/3-create-user")
def create_user(request: UserRequest):
    return {
        "message": "User created successfully",
        "data": request.dict()
    }

class SumRequest(BaseModel):
    a: int
    b: int

@app.post("/4-calculate_sum")
def calculate_sum(req: SumRequest):
    c: int 
    c = req.a + req.b
    return f"The sum of a and b is : {c}"



# uvicorn main.main:app --reload

# Ctrl + C -- TO END 

# --uvicorn main.main:app --reload   ----->  root --folder name and another main is main.py

# Program --> Print 1 to n numbers using loop

@app.get("/5-iterate/{times}")
def iterate_loop(times: int):
    results = []
    for i in range(times):
        results.append(f"Loop index: {i}")
    return results


# If input is 5 then:

# [
#   "Loop index: 0",
#   "Loop index: 1",
#   "Loop index: 2",
#   "Loop index: 3",
#   "Loop index: 4"
# ]


# ⭐ API for Variables
# ⭐ API for If-Else
# ⭐ API for For Loop
# ⭐ API for While Loop
# ⭐ API for Lists
# ⭐ API for Functions
# ⭐ API for Dictionaries
# ⭐ API for Try-Except
# ⭐ API for Strings
# ⭐ API for List Comprehension


# -----------------------------------------------------------
# 1️⃣ VARIABLES IN PYTHON
# -----------------------------------------------------------
@app.get("/variables")
def variables_demo():
    # Python variables do not need explicit type declaration.
    name = "Rajat"
    age = 25
    is_active = True

    return {
        "message": "Variables Demo",
        "name": name,
        "age": age,
        "is_active": is_active
    }


# -----------------------------------------------------------
# 2️⃣ IF-ELSE CONDITIONS
# -----------------------------------------------------------
@app.get("/check-age/{age}")
def check_age(age: int):
    # Basic if-else in Python
    if age >= 18:
        result = "You are an adult"
    else:
        result = "You are a minor"

    return {"input_age": age, "result": result}


# -----------------------------------------------------------
# 3️⃣ FOR LOOP DEMO
# -----------------------------------------------------------
@app.get("/loop/{times}")
def loop_demo(times: int):
    # range(times) means: 0 to times-1
    output = []
    for i in range(times):
        output.append(f"Index: {i}")

    return {
        "message": "For loop executed",
        "iterations": output
    }


# -----------------------------------------------------------
# 4️⃣ WHILE LOOP DEMO
# -----------------------------------------------------------
@app.get("/while/{limit}")
def while_demo(limit: int):
    result = []
    count = 0

    # Basic while loop
    while count < limit:
        result.append(f"Count is {count}")
        count += 1

    return {
        "message": "While loop executed",
        "result": result
    }


# -----------------------------------------------------------
# 5️⃣ LISTS IN PYTHON
# -----------------------------------------------------------
@app.get("/list-demo")
def list_demo():
    fruits = ["apple", "banana", "mango"]
    fruits.append("orange")  # Add item

    return {
        "message": "List Demo",
        "available_fruits": fruits
    }


# -----------------------------------------------------------
# 6️⃣ FUNCTIONS IN PYTHON
# -----------------------------------------------------------
def add_numbers(a, b):
    """Simple Python function to add two numbers"""
    return a + b


@app.get("/add/{a}/{b}")
def add_api(a: int, b: int):
    result = add_numbers(a, b)
    return {
        "message": "Function Call Demo",
        "a": a,
        "b": b,
        "sum": result
    }


# -----------------------------------------------------------
# 7️⃣ DICTIONARY DEMO
# -----------------------------------------------------------
@app.get("/dictionary")
def dictionary_demo():
    user = {
        "name": "Rajat",
        "age": 25,
        "city": "Delhi"
    }

    # Modify value
    user["city"] = "Mumbai"

    return {"message": "Dictionary Demo", "user": user}


# -----------------------------------------------------------
# 8️⃣ TRY-EXCEPT (Error Handling)
# -----------------------------------------------------------
@app.get("/divide/{a}/{b}")
def divide(a: int, b: int):
    try:
        result = a / b
    except ZeroDivisionError:
        return {"error": "Cannot divide by zero!"}

    return {"result": result}


# -----------------------------------------------------------
# 9️⃣ STRING OPERATIONS
# -----------------------------------------------------------
@app.get("/string/{text}")
def string_demo(text: str):
    return {
        "original": text,
        "uppercase": text.upper(),
        "length": len(text),
        "reversed": text[::-1]
    }


# -----------------------------------------------------------
# 🔟 LIST COMPREHENSION
# -----------------------------------------------------------
@app.get("/squares/{n}")
def squares(n: int):
    # Create a list of squares using list comprehension
    squares_list = [i*i for i in range(n)]

    return {"squares": squares_list}


# ==========================================================
# 1️⃣ CRUD OPERATIONS USING IN-MEMORY DATABASE (DICTIONARY)
# ==========================================================

# Pydantic Model for Student
class Student(BaseModel):
    name: str
    age: int
    grade: str

# Fake Database (Dictionary)
students_db: Dict[int, Student] = {}


# CREATE
@app.post("/students")
def create_student(student: Student):
    new_id = len(students_db) + 1
    students_db[new_id] = student
    return {"message": "Student created", "id": new_id, "data": student}


# READ (Get one student)
@app.get("/students/{student_id}")
def get_student(student_id: int):
    if student_id not in students_db:
        return {"error": "Student not found"}
    return students_db[student_id]


# READ ALL
@app.get("/students")
def get_all_students():
    return students_db


# UPDATE
@app.put("/students/{student_id}")
def update_student(student_id: int, updated: Student):
    if student_id not in students_db:
        return {"error": "Student not found"}
    students_db[student_id] = updated
    return {"message": "Student updated", "data": updated}


# DELETE
@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    if student_id not in students_db:
        return {"error": "Student not found"}
    del students_db[student_id]
    return {"message": "Student deleted"}


# ==========================================================
# 2️⃣ PYTHON CLASSES + OOP CONCEPTS USING API
# ==========================================================

class Car:
    """Simple OOP Class"""
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def full_name(self):
        return f"{self.brand} {self.model}"

@app.get("/car")
def car_demo():
    mycar = Car("Toyota", "Fortuner")
    return {
        "brand": mycar.brand,
        "model": mycar.model,
        "full_name": mycar.full_name()
    }


# ==========================================================
# 3️⃣ LOOPS, RECURSION & PATTERNS APIs
# ==========================================================

# FOR LOOP
@app.get("/loop/{n}")
def for_loop(n: int):
    output = [i for i in range(n)]
    return {"loop_result": output}


# WHILE LOOP
@app.get("/while/{n}")
def while_loop(n: int):
    count = 0
    result = []
    while count < n:
        result.append(count)
        count += 1
    return {"while_result": result}


# RECURSION – FACTORIAL
def factorial(num: int) -> int:
    if num == 1 or num == 0:
        return 1
    return num * factorial(num - 1)

@app.get("/factorial/{num}")
def factorial_api(num: int):
    return {"number": num, "factorial": factorial(num)}


# PATTERN PRINTING (Right Triangle)
@app.get("/pattern/{rows}")
def pattern(rows: int):
    result = []
    for i in range(1, rows + 1):
        result.append("*" * i)
    return {"pattern": result}


# ==========================================================
# 4️⃣ APIS USING PYDANTIC MODELS
# ==========================================================

class Product(BaseModel):
    name: str
    price: float
    quantity: int

@app.post("/product")
def product_info(product: Product):
    total_value = product.price * product.quantity
    return {
        "message": "Product received",
        "details": product,
        "total_value": total_value
    }


# Nested Pydantic Model Example
class Address(BaseModel):
    city: str
    pincode: int

class User(BaseModel):
    name: str
    age: int
    address: Address

@app.post("/user")
def nested_model(user: User):
    return {
        "message": "User with nested address received",
        "name": user.name,
        "city": user.address.city,
        "pincode": user.address.pincode
    }

     


# 🔥 Full FastAPI + MSSQL CRUD
# 🔥 JWT authentication full flow
# 🔥 Environment variable support
# 🔥 Logging, middleware, services
# 🔥 Modular architecture
# 🔥 Router-based project structure