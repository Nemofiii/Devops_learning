#FastAPI app
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Welcome to DevOps!"}


@app.get("/health")
def health():
    return {"status": "healthy"}
