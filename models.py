from database import Base, engine
from sqlalchemy import Column, Integer, Float, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship 
##Class to create user database
class UserDB(Base):
    __tablename__ = "Users"
    id = Column(Integer, primary_key = True)
    email = Column(String)
    hashedPassword = Column(String)
    expense = relationship("ExpenseDB", back_populates ="owner")

##Class to create expense database
class ExpenseDB(Base):
    __tablename__ = "Expenses"
    id = Column(Integer, primary_key = True)
    description = Column(String)
    amount = Column(Float)
    category = Column(String)
    date = Column(DateTime)
    userId = Column(Integer, ForeignKey("Users.id"))
    owner = relationship("UserDB", back_populates = "expense")

Base.metadata.create_all(bind=engine)