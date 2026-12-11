from fastapi import FastAPI
from todo import todo_tasks as td
from todo_validate import todo_list as tdv
app=FastAPI()
@app.get("/")
def display():
    return td
@app.post("/add")
def add_todo(tasks:tdv):
    td.append(tasks)
    return {"Status":"Successfully Added Data"}
@app.put("/edit/{serialno}")
def edit_todo(ntask:tdv,serialno:int):
    for index,value in enumerate(td):
        if serialno==value.sno:
            td[index]=ntask
            return {"Status":"Successful Update"}
            break
    return {"Status":"Failed To Update"}
@app.delete("/delete/{tname}")
def delete_todo(tname:str):
    for index,value in enumerate(td):
        if value.tnm==tname:
            td.pop(index)
            return {"Status":"Removed Data Successfully"}