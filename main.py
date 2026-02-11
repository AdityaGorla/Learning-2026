from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from fastapi import Request
from pydantic import BaseModel
import random
import string

app = FastAPI()

# Serve static files
app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

url_db = {}

class URLRequest(BaseModel):
    url: str

def generate_code(length=6):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/shorten")
def shorten_url(data: URLRequest):
    code = generate_code()
    url_db[code] = data.url
    return {
        "short_url": f"http://127.0.0.1:8000/{code}"
    }

@app.get("/{code}")
def redirect_url(code: str):
    if code not in url_db:
        return {"error": "URL not found"}
    return RedirectResponse(url_db[code])
