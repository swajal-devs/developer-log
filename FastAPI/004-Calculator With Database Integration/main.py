from sqlalchemy import create_engine,Column,String,Integer
from sqlalchemy.orm import sessionmaker,declarative_base,Session
from fastapi import FastAPI,HTTPException,status,Depends
app=FastAPI()
DATABASE_URL="sqlite:///./local_file.db"
engine=create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread":False}
)
local_session=sessionmaker(bind=engine)
Base=declarative_base()
class Records(Base):
    __tablename__="Calculator_Records"
    sno=Column(Integer,primary_key=True,index=True)
    number1=Column(Integer)
    operation=Column(String)
    number2=Column(Integer)
    result=Column(Integer)
Base.metadata.create_all(bind=engine)
def get_db():
    db=local_session()
    try:
        yield db
    finally:
        db.close()

#SEARCH FOR ALL RECORDS

@app.get("/search")
def get_record(db_tab:Session=Depends(get_db)):
    record=db_tab.query(Records).all()
    return {
        "message":"Record Fetch Successful",
        "data":record
            }
    

#FILTERS THE SEARCH

@app.get("/searchby/{s_no}")
def filtered_record(s_no:int,db_tab:Session=Depends(get_db)):
    record=db_tab.query(Records).filter(Records.sno==s_no).first()
    if not record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No data found"
        )
    return {
        "message":"Record Found",
        "data":record
    }


#ADD RECORD

@app.post("/calculate")
def calculated_record(n1:int,op:str,n2:int,db_tab:Session=Depends(get_db)):
    operator_list={'add':'+','sub':'-','mult':'*','div':'/'}
    if op not in operator_list.keys():
        raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="operator not found"
                )
    if op=="div" and n2==0:
        raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="zero division error"
            )
    result_str=f"{n1}{operator_list[op]}{n2}"
    result=eval(result_str)
    final_record=Records(number1=n1,operation=operator_list[op],number2=n2,result=result)
    db_tab.add(final_record)
    db_tab.commit()
    db_tab.refresh(final_record)
    return {"message":"record created"}


#UPDATE EXISTING RECORD

@app.put("/update/{s_no}")
def update_record(s_no:int,n1:int,op:str,n2:int,db_tab:Session=Depends(get_db)):
    record=db_tab.query(Records).filter(Records.sno==s_no).first()
    if not record:
         raise HTTPException(
              status_code=status.HTTP_404_NOT_FOUND,
              detail="Not Found"
         )
    operator_list={'add':'+','sub':'-','mult':'*','div':'/'}
    if op not in operator_list.keys():
            raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="operator not found"
                    )
    if op=="div" and n2==0:
            raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="zero division error"
                )
    result_str=f"{n1}{operator_list[op]}{n2}"
    record.result=eval(result_str)
    record.sno=s_no
    record.number1=n1
    record.number2=n2
    record.operation=operator_list[op]
    db_tab.commit()
    return{
         "message":"Record Updated SuccessFul"
    }

#DELETE RECORD

@app.delete("/delete")
def delete_data(sno:int,data:Session=Depends(get_db)):
    data_usr=data.query(Records).filter(Records.sno==sno).first()
    if not data_usr:
          raise HTTPException(
               status_code=status.HTTP_404_NOT_FOUND,
               detail="No Record Found"
          )
    data.delete(data_usr)
    data.commit()
    return{
         "message":"deletion successful"
    }


        


