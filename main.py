from fastapi import FastAPI, Request , HTTPException, status
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()
templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")

posts: list[dict] = [
    {
        "id": 1,
        "author": "Corey Schafer",
        "title": "FastAPI is Awesome",
        "content": "This framework is really easy to use and super fast.",
        "date_posted": "April 20, 2025",
    },
    {
        "id": 2,
        "author": "Jane Doe",
        "title": "Python is Great for Web Development",
        "content": "Python is a great language for web development, and FastAPI makes it even better.",
        "date_posted": "April 21, 2025",
    },
]

# html response services

@app.get("/",include_in_schema=False, name="home")
@app.get("/posts", include_in_schema=False, name="posts")
def get_results(request:Request):
    return templates.TemplateResponse(request,"home.html",{"posts":posts, "title":"Fast api by python"})

#end html response services

@app.get("/api/posts")
def get_post():
    return posts


@app.get("/api/post/{post_id}")
def get_post(post_id:int):
    for post in posts:
        if post['id'] == post_id:
            return post
    return HTTPException(status_code=status.HTTP_204_NO_CONTENT, detail="POst not found")