from pydantic import BaseModel


class TaskCreate(BaseModel):
    task: str


class TaskResponse(BaseModel):
    id: int
    task: str
    completed: bool | None

class TaskResponse(BaseModel):
    id: int
    task: str
    completed: bool | None

    class Config:
        from_attributes = True