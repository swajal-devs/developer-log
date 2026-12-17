from jose import jwt 
from datetime import datetime,timezone,timedelta
SECRET_KEY="mysecret_key"
ALGORITHM="HS256"
def create_token(data:dict):
    to_encode=data.copy()
    expiry=datetime.now(timezone.utc)+timedelta(minutes=30)
    to_encode.update({"exp":expiry})
    generate_token=jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)
    return generate_token

def decoder(data:str):
    decode_token=jwt.decode(data,SECRET_KEY,algorithms=[ALGORITHM])
    return decode_token