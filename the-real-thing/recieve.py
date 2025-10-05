from fastapi import FastAPI
from pydantic import BaseModel
import requests

app = FastAPI()
r = requests.get('http://localhost:5678/webhook/42679f21-e166-44e5-9433-1409eef116bd/42679f21-e166-44e5-9433-1409eef116bd/:to/congrats broo/:to-name/:from-name')

# Define a Pydantic model for the incoming data
# class UserData(BaseModel):
#     mock_: str
#     email: str
#     age: int

# @app.post("/users/")
# async def create_user(user: UserData):
#     """
#     Receives user data and returns a confirmation message.
#     """
#     return {"message": f"User {user.name} with email {user.email} and age {user.age} created successfully!"}


#     {
#   "mock_email_sent": true,
#   "to": "{{ $json.params.to }}",
#   "subject": "{{ $json.params.subject }}",
#   "body": "{{ $json.params.subject }}, this is a message from {{ $json.params['from-name'] }} to {{ $json.params.subject }}"
# }
@app.post('/{message}')
def get_it(message):
    print(f"new email:", {message})
    return {message}
