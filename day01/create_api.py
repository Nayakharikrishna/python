# from fastapi import FastAPI

# app = FastAPI(title = "Devops API")

# @app.get("/hello")

# def hello():
#     return{"message" : "hello welcome to Devops API"}


from fastapi import FastAPI
from day01.cpu import get_system_detail

app = FastAPI(title="hello")
app = FastAPI(title="system details")

@app.get("/hello")

def hello():
    return {"message" :"welcome home"}

@app.get("/metrics")

def matrics():
    """
    this show system details
    """
    return get_system_detail()




