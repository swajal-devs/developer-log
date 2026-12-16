from jose import jwt 
from datetime import datetime,timezone,timedelta
from fastapi import FastAPI,HTTPException,status,Depends,Header
app=FastAPI()
SECRET_KEY="my_secret_key"
ALGORITHM="HS256"


# TOKEN GENERATOR
def create_token(data:dict):
    data_copy=data.copy()
    expiry=datetime.now(timezone.utc)+timedelta(minutes=5)
    data_copy.update({"exp":expiry})
    gen_token=jwt.encode(data_copy,SECRET_KEY,algorithm=ALGORITHM)
    return gen_token;


# USER LOGIN
@app.post("/login")
def login_usr(username:str,id_no:str):
    if username=="admin" and id_no=="1234":
        token=create_token({
            "usr":username,
            "id":id_no
        })
        return token
    else:
        raise HTTPException(
            status_code=401,
            detail="Unauthorised Access"
        )

#TOKEN VERIFICATION
def verify_token(token:str=Header(None)):
    try:
        decoder=jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        return decoder
    except:
        raise HTTPException(
            status_code=401,
            detail="Invalid Token"
        )
    


#SERVING DATA TO USERS BASED ON TOKEN
@app.get("/data")
def display_data(token_data=Depends(verify_token)):
    return token_data
                 