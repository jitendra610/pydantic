'''
A model validator is used when you need to validate the entire model, 
#not just a single field.
'''
from pydantic import BaseModel, model_validator, ValidationError

class User(BaseModel):
    username: str
    password: str
    confirm_password: str

    @model_validator(mode="after")
    def validate_password(self):

        if self.password != self.confirm_password:
            raise ValueError("Passwords do not match")

        return self


try:
    user = User(
        username="john",
        password="Python12",
        confirm_password="Python123"
    )

except ValidationError as e:
    print(e)