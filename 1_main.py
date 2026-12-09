from fastapi import FastAPI

app=FastAPI()

@app.get("/")
def hello():
    return{"messeges":"Hello_eorld"}