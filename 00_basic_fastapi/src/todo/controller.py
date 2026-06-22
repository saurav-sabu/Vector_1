from fastapi import HTTPException, Depends
from src.todo.schemas import TodoCreate
from src.todo.models import TodoDB
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from src.utils.database import get_db

data = [
    {"id":1,"task":'Any'}
]

async def getAllTask(todoId:int | None = None,db:AsyncSession = None):
    if todoId:
        result = await db.execute(select(TodoDB).filter(TodoDB.id == todoId))
        return result.scalar_one_or_none()
    result = await db.execute(select(TodoDB))
    return list(result.scalars())

async def createNewTask(todoData: TodoCreate,db:AsyncSession = None):
    todo = TodoDB(
        title = todoData.title,
        description=todoData.description,
        completed=todoData.completed
    )
    db.add(todo)
    await db.commit()
    await db.refresh(todo)
    return {"newTodo":todo}

async def deleteTask(todoId:int,db:AsyncSession):
    todo = await db.execute(select(TodoDB).where(TodoDB.id == todoId))
    todo = todo.scalar_one_or_none()
    if not todo:
        raise HTTPException(status_code=404,detail="Todo Not Found")
    
    await db.delete(todo)
    await db.commit()

