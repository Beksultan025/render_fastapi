from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from backend.data.models import TaskResult, UserCase
from backend.data.database import get_task, get_all_tasks
from backend.executor import check_code

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/task")
def get_task_by_id(id: int):
    task = get_task(id)
    if task is None:
        raise HTTPException(status_code=404, detail= "Ошибка 404")
    return task

@app.post("/check", response_model=TaskResult)
def check_task(data: UserCase):
    task = get_task(data.lessonNumber)
    if task is None:
        raise HTTPException(status_code=404, detail="Задача не найдена")
    if not data.code.strip():
        raise HTTPException(status_code=400, detail="Код не может быть пустым")

    result = check_code(data, task)
    return result



@app.get("/")
def home():
    return "title"
