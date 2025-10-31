#create fast API 
from fastapi import FastAPI 
from pydantic import BaseModel
app = FastAPI()
user_db = {
    1: {"name": "Aditya", "age":27},
    2: {"name": "XYZ", "age": 26}
}
#create pydantic class 
class Users(BaseModel): 
    name: str
    age: int    

@app.put("/adduser/{user_id}")
def addUser(user_id:int, user_info:Users):
    if user_id in user_db:
        user_db[user_id]= user_info.dict()
        return {"message": "User updated Successfully", "user": user_db[user_id]}
    else: 
        return {"message": "user_id not found"}
@app.delete("/deleteUser/{user_id}")
def delUser(user_id:int):
    if user_id in user_db:
        del user_db[user_id]
        return "message: User deleted successfully"
    else: 
        return "error user not found!"
print(user_db)