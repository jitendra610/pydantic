
from pydantic import BaseModel, Field, field_validator

class User(BaseModel):
    id: int
    name: str
    age: int
    email: str
  
    @field_validator("age")
    @classmethod
    def validate_age(cls, value):
        if value < 18:
            raise ValueError("Age must be at least 18")
        return value
    
input_data = {
    "id": 1,
    'name': "John Doe",
    'age': 37,  
    'email': "jitendramada@gmail.com"
}

user = User(**input_data)

try:
    user = User(**input_data)    
    print(user)   
except ValueError as e:
    print(f"Validation error: {e}") 