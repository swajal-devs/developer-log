from fastapi import FastAPI,HTTPException,Depends,status
from database import userData,userInfo,get_db
from authentication import create_token,decoder
from sqlalchemy.orm import Session
app=FastAPI()

#CREATE USER
@app.post("/create-user")
def user_login(username:str,passwd:str,db:Session=Depends(get_db)):
    user_data=userInfo(id_name=username,password=passwd)
    db.add(user_data)
    db.commit()
    db.refresh(user_data)
    return {
        "message":"user created"
    }

#EDIT USER PASSWD
@app.put("/edit-user")
def edit_user(username:str,passwd:str,npasswd:str,db:Session=Depends(get_db)):
    usr_record=db.query(userInfo).filter(userInfo.id_name==username).first()
    if usr_record :
        passwd_usr=usr_record.password
        if passwd_usr==passwd:
            usr_record.password=npasswd
            db.commit()
            return{
                "Status":"Data Updated",
                "New Password":npasswd
            }
        else:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Wrong Password"

            )
    else:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User Not Found"
        )

#DELETE USER
@app.delete("/delete-user")
def delete_user(username:str,passwd:str,db:Session=Depends(get_db)):
    usr_record=db.query(userInfo).filter(username==userInfo.id_name).first()
    if usr_record and usr_record.password==passwd:
        db.delete(usr_record)
        db.commit()
        return{
            "Message":"User Deleted SuccessFully"
        }
    else:
        raise HTTPException(
            status_code=404,
            detail="User Not Found or Wrong Password"
        )

#LOGIN USER
@app.post("/login-user")
def login_user(username:str,passwd:str,db:Session=Depends(get_db)):
    usr_record=db.query(userInfo).filter(username==userInfo.id_name).first()
    if usr_record:
        if passwd==usr_record.password:
            token=create_token(
                {
                    "username":username,
                    "role":"User"
                }
            )
            return {"Access Token":token}
        else:
            raise HTTPException(
                status_code=401,
                detail="Unauthorised Access"
            )

#STORING DATA BY LOGIN USER
@app.post("/store-user-data")
def store_data(token:str,data:str,db_data:Session=Depends(get_db)):
    try:
        decoded_token=decoder(token)
        inputdata=userData(id_name=decoded_token["username"],usr_data=data)
        db_data.add(inputdata)
        db_data.commit()
        db_data.refresh(inputdata)
        return{
            "messsage":"data stored"
        }
    except:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Can Not Proceeed"

        )

#GET USER DATA
@app.post("/get-user-data")
def get_data(token:str,db_data:Session=Depends(get_db)):
    try:
        decoded_token=decoder(token)
        records=db_data.query(userData).filter(userData.id_name==decoded_token["username"]).first()
        return {
            "User Data":[
                {"id":records.id_name,"data":records.usr_data}
            ]
        }
    except:
        raise HTTPException(
            status_code=404,
            detail="Can Not Proceed"
        )
