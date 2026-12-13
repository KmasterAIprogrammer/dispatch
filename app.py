from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI()
app.mount("/ui", StaticFiles(directory="ui"), name="ui")


@app.get("/")
def home():
    return FileResponse("ui/index.html")

from pydantic import BaseModel, Field
import engine


class Query(BaseModel):
    q: str = Field(min_length=1, max_length=1000)
    document: str = Field(default="", max_length=150000)
    model: bool = False


@app.post("/api")
def api(request: Query):
    return engine.plan(request.q)
