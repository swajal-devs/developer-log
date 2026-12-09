from fastapi import FastAPI, status, HTTPException, Depends,Header
from pydantic import BaseModel

app = FastAPI()
records = []

def verify_tkn(token_value: str= Header()):
    if token_value != "123":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Unauthorised Access"
        )
    return token_value

class Record(BaseModel):
    sno: int
    title: str
    exp: int
    date: str

@app.get("/")
def display_records():
    return records

@app.post("/add-expense", status_code=status.HTTP_201_CREATED)
def add_record(usr_record: Record, token_value: str = Depends(verify_tkn)):
    records.append(usr_record)
    return {
        "Status": status.HTTP_201_CREATED,
        "Detail": "Data Recorded"
    }

@app.put("/edit-expense",status_code=status.HTTP_200_OK)
def edit_record(seno: int, usr_record: Record, token_value: str = Depends(verify_tkn)):
    if seno <= 0:
        raise HTTPException(
            status_code=status.HTTP_406_NOT_ACCEPTABLE,
            detail="Not Accepted"
        )
    for index, value in enumerate(records):
        if value.sno == seno:
            records[index] = usr_record
            return {
                "Status": status.HTTP_202_ACCEPTED,
                "Detail": "Data Updated"
            }
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="No Record Found"
    )

@app.delete("/delete-expense")
def delete_record(seno: int, token_value: str = Depends(verify_tkn)):
    for index, value in enumerate(records):
        if value.sno == seno:
            records.pop(index)
            return {
                "Status": status.HTTP_200_OK,
                "Detail": "Deleted"
            }
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="No Record Found"
    )
