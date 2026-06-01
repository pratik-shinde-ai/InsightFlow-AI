from fastapi import FastAPI

app=FastAPI()

@app.get("/")
def file_upload():
    return "Hello Radha"


