from sqlmodel import Field, Session, SQLModel, create_engine
from datetime import datetime


class AttackLog(SQLModel, table = True):
    id : int | None = Field(default=None, primary_key=True)
    ip : str
    username :  str
    password : str
    country : str | None = Field(default=None)
    city : str | None = Field(default = None)
    timestamp : datetime = Field(default_factory=datetime.utcnow)


engine = create_engine("postgresql://postgres:1@172.168.1.10:5432/honeypot")

SQLModel.metadata.create_all(engine)


