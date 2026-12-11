from fastapi import FastAPI
from pydantic import BaseModel
class todo_list(BaseModel):
    sno:int #SERIALNO
    tnm:str #TASK NAME
    dt:str #DATE
    stat:bool #STATUS