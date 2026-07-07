from fastapi import status, HTTPException, APIRouter, Depends
from schemas import User, Expense, UserResponse, ExpenseResponse
from models import UserDB, ExpenseDB
from database import sessionMaker
from auth import hashPassword, verifyPassword, generateJwtToken, getCurrentUserEmail
from fastapi.security import OAuth2PasswordRequestForm
from datetime import datetime
from sqlalchemy import extract, func

router = APIRouter()

##Post function to sign up user
@router.post("/Signup", status_code = status.HTTP_201_CREATED, response_model = UserResponse)
def signup(user:User):
    db = sessionMaker()
    newUser = UserDB(email = user.email, hashedPassword = hashPassword(user.password))
    db.add(newUser)
    db.commit()
    db.close()
    return user

##Post function to login user
@router.post("/Login")
def login(formData:OAuth2PasswordRequestForm = Depends()):
    db = sessionMaker()
    foundUser = db.query(UserDB).filter(UserDB.email == formData.username).first()
    if foundUser != None:
        if verifyPassword(formData.password, foundUser.hashedPassword):
            token = generateJwtToken({"sub": formData.username})
            return {"access_token":token, "token_type":"bearer"}
        else:
            raise HTTPException(status_code = 401, detail = "Unauthorized User")
    else:
        raise HTTPException(status_code = 404, detail = "User with email "+formData.username+" is not found")

##Post function to create expense
@router.post("/Expense", response_model = ExpenseResponse, status_code = status.HTTP_201_CREATED)
def createExpense(expense:Expense, email = Depends(getCurrentUserEmail)):   
    db = sessionMaker()
    user = db.query(UserDB).filter(UserDB.email == email).first()
    userId = user.id
    newExpense= ExpenseDB(userId = userId, amount = expense.amount, description = expense.description, category = expense.category, date = datetime.now())
    db.add(newExpense)
    db.commit()
    db.close()
    return expense

##Get function to get all expense filtered by category and/or date
@router.get("/Expense")
def getExpenseListFiltered(category: str = None, month: str = None, year: str= None , email = Depends(getCurrentUserEmail)):
    db = sessionMaker()
    query = db.query(ExpenseDB)
    user = db.query(UserDB).filter(UserDB.email == email).first()
    user_Id = user.id
    query = query.filter(ExpenseDB.userId== user_Id)
    if category:
        query = query.filter(ExpenseDB.category == category)
    if month:
        query = query.filter(extract('month', ExpenseDB.date)==month)
    if year:
        query = query.filter(extract('year', ExpenseDB.date)==year)
    result = query.all()
    return result

##Put function to edit expense
@router.put("/Expense/{id}")
def updateExpense(id:int,expense:Expense, email = Depends(getCurrentUserEmail)):
    db = sessionMaker()
    foundExpense = db.query(ExpenseDB).filter(ExpenseDB.id == id).first()
    user = db.query(UserDB).filter(UserDB.email == email).first()
    theId = user.id
   
    if foundExpense == None:
        raise HTTPException(status_code = 404, detail = "Expense Not Found")
    else:
        if foundExpense.userId == theId:
            foundExpense.amount = expense.amount
            foundExpense.description = expense.description
            foundExpense.category = expense.category
            foundExpense.date = datetime.now()
            db.commit()
            db.close()
            return "Expense has been succesfully updated."
        else:
            raise HTTPException(status_code = 403, detail = "You are trying to edit someone else's expense.")

    
##Delete function to delete expense
@router.delete("/Expense/{id}")
def deleteExpense(id:int, email = Depends(getCurrentUserEmail)):
    db = sessionMaker()
    foundExpense = db.query(ExpenseDB).filter(ExpenseDB.id == id).first()
    user = db.query(UserDB).filter(UserDB.email == email).first()
    userId = user.id
    if foundExpense == None:
        raise HTTPException(status_code = 404, detail = "Expense Not Found")
    else:
        if foundExpense.userId == userId:
            db.delete(foundExpense)
            db.commit()
            db.close()
            return "Expense has been succesfully deleted."
        else:
            raise HTTPException(status_code = 403,detail = "You are trying to delete someone else's expense.")
    

##Get function to summarize expense grouped by category with total based of timeline
@router.get("/Summary/Expense")
def getSummary(month: int=None, year: int = None, email = Depends(getCurrentUserEmail)):
    db = sessionMaker()
    query = db.query(ExpenseDB.category, func.sum(ExpenseDB.amount))
    user = db.query(UserDB).filter(UserDB.email == email).first()
    query = query.filter(ExpenseDB.userId == user.id)
    if month:
        query = query.filter(extract('month', ExpenseDB.date )== month)
    if year:
        query = query.filter(extract('year', ExpenseDB.date)==year)
    result = query.group_by(ExpenseDB.category).all()
    return [{"Category": row[0], "Total": row[1]} for row in result]

