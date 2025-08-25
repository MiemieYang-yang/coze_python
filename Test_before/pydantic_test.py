from pydantic import BaseModel, EmailStr

# 定义数据模型
class User(BaseModel):
    name: str
    age: int
    email: EmailStr
    is_active: bool = True

user1 = User(name="Alice", age=30, email="alice@example.com")
print(user1.dict())

try:
    user2 = User(name="Bob", age="25", email="invalid-email")
except Exception as e:
    print(e)