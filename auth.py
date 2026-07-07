from passlib.context import CryptContext
from jose import jwt
from datetime import datetime, timedelta
from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends
pwdContext = CryptContext(schemes = ["bcrypt"], deprecated = "auto")
oauth2_scheme= OAuth2PasswordBearer(tokenUrl = "Login")

##JWT
SECRET_KEY = "SUPER_SUPERY_SUPERO_LONG_KEY"
ALGORITHM = "HS256"
EXPIRATION_MINUTE = 30

##Function to hash any password
def hashPassword(password:str):
    return pwdContext.hash(password)


##Function to verify password 
def verifyPassword(password:str, hashedPassword:str):
    return pwdContext.verify(password,hashedPassword)

##Function to generate JWT TOKEN
def generateJwtToken(data:dict):
    dayta = data.copy()
    time = datetime.utcnow()
    time+= timedelta(minutes = EXPIRATION_MINUTE)
    dayta.update({"exp":time})
    token = jwt.encode(dayta, SECRET_KEY, algorithm = ALGORITHM)
    return token

##Function to get current user email 
def getCurrentUserEmail(token = Depends(oauth2_scheme)):
    payload = jwt.decode(token, SECRET_KEY, algorithms = [ALGORITHM])
    email = payload.get("sub")
    return email
