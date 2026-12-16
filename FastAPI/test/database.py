from sqlalchemy import create_engine,String,Integer,Column,ForeignKey
from sqlalchemy.orm import sessionmaker,declarative_base
DATABASE_URL="sqlite:///your_database.db"
engine=create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread":False}
)
local_session=sessionmaker(bind=engine)
Base=declarative_base()

class userInfo(Base):
    __tablename__="UserInfo"
    id_name=Column(String,primary_key=True)
    password=Column(String)

class userData(Base):
    __tablename__="Users_Data"
    sno=Column(Integer,primary_key=True,index=True)
    id_name=Column(String,ForeignKey("UserInfo.id_name"))
    usr_data=Column(String)
    expiry=Column(Integer)
Base.metadata.create_all(bind=engine)
def get_db():
    db=local_session()
    try:
        yield db
    finally:
        db.close()
