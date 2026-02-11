# URL Shortener – FastAPI

A simple full-stack URL shortener built with FastAPI and a vanilla HTML/CSS/JavaScript frontend.

## Features
- Shorten long URLs
- Redirect using short codes
- REST API with FastAPI
- Frontend using HTML, CSS, and JavaScript
- Swagger UI for API testing

## Tech Stack
- Python
- FastAPI
- Jinja2
- HTML / CSS / JavaScript

## How to Run Locally

```bash
git clone <your-repo-url>
cd url-shortener-fastapi
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
