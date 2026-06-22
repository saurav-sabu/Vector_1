from fastapi import APIRouter, Depends
from src.todo.controller import getAllTask, createNewTask, deleteTask
from src.todo.schemas import TodoCreate, TodoResponse
from src.utils.database import get_db
from sqlalchemy.ext.asyncio import AsyncSession

todoRoute = APIRouter(prefix="/todo")

@todoRoute.get("/",status_code=200,response_model=list[TodoResponse])
async def getAllTodos(db:AsyncSession = Depends(get_db)):
    return await getAllTask(None,db)

@todoRoute.get("/{todoId}",status_code=200,response_model=TodoResponse)
async def getOneTodos(todoId:int,db:AsyncSession = Depends(get_db)):
    return await getAllTask(todoId,db)

@todoRoute.post("/",status_code=201,response_model=TodoResponse)
async def createNewTodo(todoData: TodoCreate,db:AsyncSession = Depends(get_db)):
    return await createNewTask(todoData,db)

@todoRoute.delete("/",status_code=204)
async def deleteOneTodos(todoId:int,db:AsyncSession = Depends(get_db)):
    return await deleteTask(todoId,db)

