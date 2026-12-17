from fastapi import FastAPI,HTTPException,Depends
from database import userData,userInfo,get_db
from authentication import create_token,decoder
from sqlalchemy.orm import Session
app=FastAPI()

#CREATE USER
@app.post("/login-user")
def user_login(username:str,passwd:str,db:Session=Depends(get_db)):
    encoded_passwd=create_token({"pass":passwd})
    user_data=userInfo(id_name=username,password=encoded_passwd)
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
        passwd_encoded=usr_record.password
        passwd_decoded=decoder(passwd_encoded)
        if passwd_decoded=={"pass":passwd}:
            usr_record.password=create_token({"pass":npasswd})
            db.commit()
            return{
                "Status":"Data Updated",
                "New Password":npasswd
            }
