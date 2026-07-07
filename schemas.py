from pydantic import BaseModel
from datetime import datetime

##Class to create user object
class User(BaseModel):
    email:str
    password:str

##Class to create user object but only containing data that can be sent back to client
class UserResponse(BaseModel):
    email:str


##Class to create expense object 
class Expense(BaseModel):
    amount:float
    description:str
    category:str
    date:datetime


##Class to create expense object but only containing data that can be sent back to client
class ExpenseResponse(BaseModel):
    amount:float
    description:str
    category:str
    date:datetime
