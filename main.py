
from fastapi import FastAPI

app = FastAPI(
    title="EC2 FastAPI Test",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "FastAPI is running on EC2 AMI.... build with updated code 2"
    }

@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {
        "user_id": user_id,
        "name": "Pratik",
        "status": "active"
    }
