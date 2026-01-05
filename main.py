from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Hello World"}

@app.get("/today")
def today():
    return {"info": "This is my second GET route"}
