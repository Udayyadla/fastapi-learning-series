from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# 1. Basic GET route
@app.get("/")
def home():
    return {"message":"Hello World"}

#2. Route with path parameter
@app.get("/welcome/{name}")
def welcome(name:str):
    return {"message":f"Hello, {name}"}

# 3. POST route to add two numbers
class AddRequest(BaseModel):
    a:float
    b:float

@app.post("/add")
def add_numbers(numbers:AddRequest):
    result = numbers.a+numbers.b
    return {
        "a":numbers.a,
        "b":numbers.b,
        "sum":result

            }
    
    
