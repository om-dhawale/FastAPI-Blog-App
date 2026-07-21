from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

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

@app.get("/", include_in_schema=False, name="home")
@app.get("/posts", include_in_schema=False, name="posts")
def home(request: Request):
    return templates.TemplateResponse(request, "home.html", {"posts": posts, "title": "home"})

@app.get("/api/posts")
def get_posts():
    return posts