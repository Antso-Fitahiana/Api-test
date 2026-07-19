from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
    return {"message": "Hello, world !", "status": "ok"}


@app.get("/user")
def get_user():
    return {
        "id": 1,
        "name": "Antso",
        "email": "antso@example.com",
        "country": "Madagascar"
    }
