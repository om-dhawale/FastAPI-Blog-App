from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

posts: list[dict] = [
    {
        "id": 1,
        "author":"Corey Schafer",
        "title": "FastAPI is Awesome",
        "content": "This framework is really easy to use",
        "date_posted": "July 20, 2026",
    },
    {
        "id": 2,
        "author":"Jim Carrey",
        "title": "Python is great",
        "content": "The language is so easy to understand for beginners",
        "date_posted": "July 21, 2026",
    },
]

@app.get("/", response_class=HTMLResponse)
def home():
    return f"<h1>{posts[0]['title']}</h1>"

@app.get("/posts")
def get_posts():
    return posts