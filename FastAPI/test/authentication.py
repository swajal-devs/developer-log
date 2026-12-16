from jose import jwt 
SECRET_KEY="mysecret_key"
ALGORITHM="HS256"
def create_token(data:dict):
    to_encode=data.copy()
    generate_token=jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)
    return generate_token

def decoder(data:str):
    decode_token=jwt.decode(data,SECRET_KEY,algorithms=[ALGORITHM])
    return decode_token