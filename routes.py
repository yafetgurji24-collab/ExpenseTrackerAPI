from fastapi import status, HTTPException, APIRouter, Depends
from schemas import User, Expense, UserResponse, ExpenseResponse
from models import UserDB, ExpenseDB
from database import sessionMaker
from auth import hashPassword, verifyPassword, generateJwtToken
from fastapi.security import OAuth2PasswordRequestForm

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

