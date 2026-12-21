# Users endpoints

#This package is used to create the FastAPI application and define the endpoints for the users route.
from fastapi import FastAPI
#This package is used to create data models for request and response bodies in FastAPI.
from pydantic import BaseModel

# To run the FastAPI app, use the command:
# python -m uvicorn users:app --reload


# Now we will create a new FastAPI app instance for the users endpoints
app = FastAPI()

# Create a GET endpoint for the users route
@app.get("/users_json/")

# Create an asynchronous function that will return a Json response with a list of users
async def users_json():
    return [{"first_name": "John", "last_name": "Doe", "email": "john.doe@example.com"},
            {"first_name": "Jane", "last_name": "Smith", "email": "jane.smith@example.com"}, 
            {"first_name": "Alice", "last_name": "Johnson", "email": "alice.johnson@example.com"}
            ]

class User(BaseModel):
    id: int
    first_name: str
    last_name: str
    email: str

users_list = [User(id=1, first_name="John", last_name="Doe", email="john.doe@example.com"), 
            User(id=2, first_name="Jane", last_name="Smith", email="jane.smith@example.com"), 
            User(id=3, first_name="Alice", last_name="Johnson", email="alice.johnson@example.com")
         ]

@app.get("/users_list/")
# Now we will create an asynchronous function that will return a list of users using the User model defined above
async def users():
    return users_list

@app.get("/users/{id}")
async def user(id: int):
    return 