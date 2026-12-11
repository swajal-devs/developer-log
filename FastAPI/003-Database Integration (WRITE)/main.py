from sqlalchemy import create_engine,Column,Integer,String
from sqlalchemy.orm import sessionmaker,declarative_base,Session
from fastapi import FastAPI,Depends
app=FastAPI()
DATABASE_URL="sqlite:///./local_file.db"
engine=create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread":False}
)
local_session=sessionmaker(bind=engine)
Base=declarative_base()
class Records(Base):
    __tablename__="STUDENT_MARKS"
    roll_no=Column(String,primary_key=True)
    name=Column(String)
    marks=Column(Integer)
Base.metadata.create_all(bind=engine)
def get_db():
    db=local_session()
    try:
        yield db
    finally:
        db.close()
@app.post("/add")
def add_record(roll_no:str,name:str,marks:int,g1:Session=Depends(get_db)):
    usr_record=Records(roll_no=roll_no,name=name,marks=marks)
    g1.add(usr_record)
    g1.commit()
    g1.refresh(usr_record)
    return {"Message":"Done Successfully"}

