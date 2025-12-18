from pydantic import BaseModel
from typing import List

class TaskCase(BaseModel):
    input: str
    expected_output: str

class UserCase(BaseModel):
    lessonNumber: int
    code: str

class Tasks(BaseModel):
    lessonNumber: int
    task: str
    description: str
    task_cases: List[TaskCase]

class TaskResult(BaseModel):
    passed: bool
    countPassed: int
    message: str