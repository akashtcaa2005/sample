from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "Welcome to the Backend API!",
        "status": "Running"
    }

@app.get("/about")
def about():
    return {
        "project": "Sample Backend",
        "language": "Python",
        "framework": "FastAPI"
    }

@app.get("/hello/{name}")
def hello(name: str):
    return {
        "message": f"Hello, {name}!"
    }